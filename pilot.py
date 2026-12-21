"""Deterministic MH370 diagnostic grid. No geographic target estimation."""
from collections import Counter
import json
from math import asin, atan2, cos, degrees, dist, pi, radians, sin, sqrt
from statistics import mean, median

from audit import check_ga, check_log
from measurements import (BIAS, C, ROOT, acars_sensitivity, bfo, calibrate, check,
                          delay_us, ecef, epoch, flight_checks, interpolate, orbit,
                          ranging, read)

EARTH = 6371.0
HEIGHT = 10.0
# Satellite oscillator and ground station correction (Hz), Ashton Table 9.
CORRECTIONS = (-1, -1, -18, -29, -38)
TOLERANCE = 7.0


def destination(point, course, distance):
    y, x = point
    d = distance / EARTH
    z = asin(sin(y)*cos(d)+cos(y)*sin(d)*cos(course))
    return z, x+atan2(sin(course)*sin(d)*cos(y), cos(d)-sin(y)*sin(z))


def bearing(p, q):
    y, x = p
    z, w = q
    return atan2(sin(w-x)*cos(z), cos(y)*sin(z)-sin(y)*cos(z)*cos(w-x))


def solve(fn, a, b):
    fa, fb = fn(a), fn(b)
    if fa*fb > 0:
        return None
    for _ in range(40):
        c = (a+b)/2
        if fa*fn(c) <= 0:
            b = c
        else:
            a = c
    return (a+b)/2


def crossing(p, travel, sat, radius):
    """Use the southwestern/southern crossing branch, never force a solution."""
    def residual(course):
        return dist(ecef(*destination(p, course, travel), HEIGHT), sat) - radius
    towards = bearing(p, (atan2(sat[2],sqrt(sat[0]**2+sat[1]**2)),atan2(sat[1],sat[0])))
    course = solve(residual, towards-pi, towards)
    if course is None:
        return None
    q = destination(p, course, travel)
    if q[0] >= p[0]:
        return None
    check(abs(residual(course)) < 1e-5, "Arc intersection residual")
    return q


def input_arcs(selected):
    states = orbit()
    arcs = []
    for name in ("S06","S07","S08","S09","S11","S12"):
        row = selected[name]
        t = epoch(row["utc"])
        state = interpolate(states, t)
        correction = 4600 if row["channel"] == "R600" else 0
        time_us = int(row["raw_bto_us"]) - correction
        arcs.append((t, state, ranging(state[0], time_us), int(row["raw_bfo_hz"])))
    return arcs


def trajectory(arcs, latitude, kph):
    sat = arcs[0][1][0]
    lon = solve(lambda x: dist(ecef(latitude,x,HEIGHT),sat)-arcs[0][2],
                radians(65), radians(140))
    if lon is None:
        return None
    path = [(latitude,lon)]
    for old, new in zip(arcs,arcs[1:]):
        q = crossing(path[-1], kph*(new[0]-old[0])/3600, new[1][0], new[2])
        if q is None:
            return None
        path.append(q)
    return path


def cruise_errors(arcs, path, kph):
    result = []
    for i, extra in enumerate(CORRECTIONS):
        outbound = bearing(path[i],path[i+1])
        inbound = bearing(path[i],path[i-1])+pi if i else outbound
        heading = atan2(sin(outbound)+sin(inbound),cos(outbound)+cos(inbound))
        _, state, _, measured = arcs[i]
        result.append(bfo(state,*path[i],HEIGHT,heading,kph,extra)-measured)
    return result


def last_pair(arcs, path, kph, s13):
    """Predict S13 from a fitted S12. Do not refit the 00:11 heading or use final BFO."""
    t = epoch(s13["utc"])
    dt = t-arcs[-1][0]
    last_course = bearing(path[-1],path[-2])+pi
    p = destination(path[-1], last_course, kph*dt/3600)
    sat = interpolate(orbit(),t)[0]
    model = BIAS + delay_us(sat, ecef(*p,HEIGHT))
    raw = int(s13["raw_bto_us"])
    n = round((raw-model)/7820)
    check(n == 4, "Unexpected terminal timing anomaly, verify channel alignment")
    return raw-n*7820-model


def spread(values):
    if not values:
        return None
    return dict(min=min(values), median=median(values), max=max(values))


def call_error(path, arcs, kph, observations):
    """Out-of-fit check. Approximate correction is constant over this 61 s call."""
    start, end = path[3:5]  # 22:41 and 00:11
    start_course = bearing(start, end)
    errors = []
    for t, state, observed in observations:
        check(arcs[3][0] < t < arcs[4][0], "Call timestamp outside leg")
        point = destination(start, start_course, kph*(t-arcs[3][0])/3600)
        predicted = bfo(state, *point, HEIGHT, bearing(point, end), kph, -33)
        errors.append(predicted-observed)
    return mean(errors)


def scan(selection, frames):
    selected = {r["id"]: r for r in selection}
    arcs = input_arcs(selected)
    terminal = selected["S13"]
    ephemeris = orbit()
    call = [(epoch(r["utc"]),interpolate(ephemeris,epoch(r["utc"])),int(r["bfo_hz"]))
            for r in frames if r["family"]=="C" and r["utc"][11:13]=="23"]
    check(len(call) == 29, "Incomplete call")
    counts, last, clock, s13, bins = Counter(), [], [], [], Counter()
    call_errors = []
    for quarter in range(-16,25):
        for knots in range(375,501,5):
            kph = knots*1.852
            counts["tried"] += 1
            path = trajectory(arcs, radians(quarter/4), kph)
            if path is None:
                continue
            counts["crossed"] += 1
            errors = cruise_errors(arcs, path, kph)
            worst = max(map(abs,errors))
            for threshold in (5,7,9):
                if worst <= threshold:
                    counts[f"within_{threshold}_hz"] += 1
            if worst > TOLERANCE:
                continue
            # The final BFO is a diagnostic only.
            hdg = bearing(path[-1],path[-2])+pi
            predicted = bfo(arcs[-1][1],*path[-1],HEIGHT,hdg,kph,-38)
            last.append(predicted-arcs[-1][3])
            residual = last_pair(arcs,path,kph,terminal)
            s13.append(residual)
            call_errors.append(call_error(path,arcs,kph,call))
            clock.append(residual+4*(7820-7812.5))
            bins[knots] += 1
    keys = ("tried","crossed","within_5_hz","within_7_hz","within_9_hz")
    return dict(counts={key:counts[key] for key in keys}, speed_knots=dict(sorted(bins.items())),
                call_mean_error_hz=spread(call_errors),
                also_within_call_7hz=sum(abs(e)<=7 for e in call_errors),
                s12_level_bfo_pred_minus_obs_hz=spread(last),
                s13_obs_minus_pred_us=spread(s13),
                s13_clock_period_sensitivity_us=spread(clock),
                s13_corrected_us=int(terminal["raw_bto_us"])-4*7820,
                pair_spacing_s=epoch(terminal["utc"])-arcs[-1][0])


def run():
    selection = read("satcom-review.csv")
    frames = read("receptions.csv")
    measurements = check_log(frames,selection)
    ga = check_ga(read("ga-review.csv"))
    cal = calibrate()
    flight = flight_checks(cal["train_bias_us"],frames)
    acars = acars_sensitivity(cal["train_bias_us"],frames)
    return dict(scope="Exploratory diagnostic only. No area ranking or location estimate.",
                log=measurements, ga=ga, ground=cal, early_flight=flight, acars=acars,
                late_grid=scan(selection,frames))


def rounded(x):
    if isinstance(x, float):
        return round(x, 5)
    if isinstance(x, dict):
        return {k:rounded(v) for k,v in x.items()}
    if isinstance(x, list):
        return [rounded(y) for y in x]
    return x


if __name__ == "__main__":
    output = json.dumps(rounded(run()),ensure_ascii=False,indent=2,allow_nan=False)
    (ROOT/"pilot-results.json").write_text(output+"\n",encoding="utf-8")
    print(output)
