"""Reproduce published MH370 SATCOM checks. All distances in km, times UTC."""
import csv
from datetime import datetime
from math import atan2, cos, dist, hypot, radians, sin, sqrt
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent
C = 299792.458
PERTH = (-2368.8, 4881.1, -3342.0)
KLIA = (-1293.0, 6238.3, 303.5)
BIAS = -495679.0  # Ashton et al., Eq. 1 and Table 3 in microseconds
NOMINAL = (42164 * cos(radians(64.5)), 42164 * sin(radians(64.5)), 0.)
UP_HZ = 1646.6525e6
DOWN_HZ = 3615.1525e6


def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check(ok, message):
    if not ok:
        raise ValueError(message)


def epoch(utc):
    check(utc.endswith("Z"), "Expected ISO 8601 UTC time")
    return datetime.fromisoformat(utc[:-1] + "+00:00").timestamp()


def vector(row, velocity=False):
    return tuple(float(row[("v" + a + "_km_s") if velocity else (a + "_km")])
                 for a in "xyz")


def interpolate(samples, t):
    """Interpolate ECEF position and velocity using cubic Hermite segments.

    Ground calibration has positions only. There use linear interpolation.
    """
    for a, b in zip(samples, samples[1:]):
        if a[0] <= t <= b[0]:
            dt = b[0] - a[0]
            s = (t - a[0]) / dt
            if len(a) == 2:
                return tuple(x + (y-x)*s for x, y in zip(a[1], b[1])), None
            pos, vel = [], []
            for x, y, u, v in zip(a[1], b[1], a[2], b[2]):
                c2 = 3*(y-x) - dt*(2*u+v)
                c3 = 2*(x-y) + dt*(u+v)
                pos.append(x + s*(dt*u + s*(c2 + s*c3)))
                vel.append(u + s*(2*c2 + 3*s*c3)/dt)
            return tuple(pos), tuple(vel)
    raise ValueError("Time outside published samples")


def orbit():
    return [(epoch(r["utc"]), vector(r), vector(r, True)) for r in read("satellite.csv")]


def ecef(lat, lon, h):
    """WGS84 geodetic angles in radians and ellipsoidal height in km."""
    f = 1 / 298.257223563
    e2 = f * (2-f)
    n = 6378.137 / sqrt(1-e2*sin(lat)**2)
    r = (n+h)*cos(lat)
    return r*cos(lon), r*sin(lon), (n*(1-e2)+h)*sin(lat)


def delay_us(sat, aircraft):
    return 2e6 * (dist(sat, PERTH) + dist(sat, aircraft)) / C


def ranging(sat, bto, bias=BIAS):
    return (bto-bias)*C/2e6 - dist(sat, PERTH)


def unit(a, b):
    d = dist(a, b)
    return tuple((y-x)/d for x, y in zip(a, b))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def bfo(state, lat, lon, h, course, kph, correction, vertical_m_s=0):
    """Ashton Eq. 2 with supplied satellite+EAFC term. Positive vertical is up."""
    sat, vs = state
    ac = ecef(lat, lon, h)
    vn, ve = kph*cos(course)/3600, kph*sin(course)/3600
    vh = (-vn*sin(lat)*cos(lon)-ve*sin(lon),
          -vn*sin(lat)*sin(lon)+ve*cos(lon), vn*cos(lat))
    normal = (cos(lat)*cos(lon), cos(lat)*sin(lon), sin(lat))
    relative = tuple(v + vertical_m_s*n/1000 - w for v, n, w in zip(vh, normal, vs))
    up = dot(relative, unit(ac, sat))*UP_HZ/C
    down = dot(vs, unit(sat, PERTH))*DOWN_HZ/C
    comp = -dot(vh, unit(ac, NOMINAL))*UP_HZ/C
    return 150.0 + correction + up + down + comp


def calibrate():
    rows = read("ground-geometry.csv")
    cal = read("calibration.csv")
    check(len(rows) == 7 and len(cal) == 17, "Incomplete ground tables")
    samples = [(epoch(r["utc"]), vector(r)) for r in rows]
    geom = [abs(dist(vector(r), p) - float(r[k])) for r in rows
            for p, k in [(PERTH, "perth_km"), (KLIA, "klia_km")]]
    paper = [int(r["bto_us"])-int(r["reported_delay_us"]) for r in cal]
    errs = [(BIAS-b)*C/1e6 for b in paper]  # expected minus predicted path
    reference = max(abs(float(r["reported_path_error_km"])) for r in cal)
    check(max(geom) < .2, "Published distance mismatch")
    check(abs(mean(paper)-BIAS) <= 1, "Published clock fit mismatch")
    check(abs(max(map(abs, errs))-reference) <= .3, "Published peak mismatch")
    inferred = [float(r["bto_us"])-delay_us(interpolate(samples, epoch(r["utc"]))[0], KLIA)
                for r in cal]
    fit = mean(inferred[:11])
    test = [(fit-b)*C/2e6 for b in inferred[11:]]
    return dict(t2_max_km=max(geom), t3_mean_us=mean(paper), t3_peak_km=max(map(abs, errs)),
                t3_row_max_delta_km=max(abs(e-float(r["reported_path_error_km"]))
                                        for e, r in zip(errs, cal)),
                train_bias_us=fit, test_slant_km=test,
                test_rmse_km=sqrt(mean(e*e for e in test)))


def flight_checks(fit, frames):
    # Table 9 early positions, with more precise 17:07 values from Tables 7-8.
    # h is an assumption. Estimated velocities ignore climb and aircraft winds.
    params = [(2.8, 101.7, 0, 333, 435, 27, 105),
              (4., 102.2, 10, 25, 848, 26, 125),
              (5.27, 102.79, 10, 25, 867, 24.2, 129.7)]
    early = [r for r in frames if r["utc"] < "2014-03-07T18:00"]
    check(len(early) == 3, "Missing early receptions")
    states = orbit()
    result = []
    for r, (y, x, h, track, speed, eafc, literature) in zip(early, params):
        state = interpolate(states, epoch(r["utc"]))
        lat, lon = radians(y), radians(x)
        expected = ranging(state[0], int(r["bto_us"]), fit)
        def error(z):
            return dist(ecef(lat, lon, z), state[0])-expected
        pred = bfo(state, lat, lon, h, radians(track), speed, eafc)
        diff = pred-int(r["bfo_hz"])
        result.append(dict(utc=r["utc"], assumed_height_km=h, slant_error_km=error(h),
                           at_0km=error(0), at_11km=error(11), bfo_pred_hz=pred,
                           paper_pred_hz=literature, observed_hz=int(r["bfo_hz"]),
                           bfo_error_hz=diff, flag=abs(error(h))>9 or abs(diff)>7))
    return result


def acars_sensitivity(fit, frames):
    """Post-hoc check with report Fig. 1.9H and the final longitude from Tables 1.9A/2.4A."""
    states = orbit()
    samples = read("acars.csv")
    results = []
    for r, i, eafc in zip(frames[:3], [0, 2, 4], [27, 26, 24.2]):
        a, b = samples[i:i+2]
        t, start, stop = epoch(r["utc"]), epoch(a["utc"]), epoch(b["utc"])
        span = stop-start
        f = (t-start)/span
        check(0 <= f <= 1.13, "Outside short ACARS segment")
        def value(k):
            return (1-f)*float(a[k]) + f*float(b[k])
        lat, lon = radians(value("lat_deg")), radians(value("lon_deg"))
        h = value("height_ft")*.0003048
        # Approximate local motion from two samples. Not instantaneous flight data.
        vn = 6371.0*radians(float(b["lat_deg"])-float(a["lat_deg"]))/span
        ve = 6371.0*cos(lat)*radians(float(b["lon_deg"])-float(a["lon_deg"]))/span
        vz = (float(b["height_ft"])-float(a["height_ft"]))*0.3048/span
        speed, track = 3600*hypot(vn, ve), atan2(ve, vn)
        state = interpolate(states, t)
        expected = ranging(state[0], int(r["bto_us"]), fit)
        def range_error(x):
            return dist(ecef(lat, x, h), state[0])-expected
        def freq_error(climb):
            return bfo(state, lat, lon, h, track, speed, eafc, climb)-int(r["bfo_hz"])
        results.append(dict(utc=r["utc"], extrapolation_s=max(0., t-stop),
                            height_km=h, mean_climb_m_s=vz, slant_error_km=range_error(lon),
                            level_error_hz=freq_error(0), climb_error_hz=freq_error(vz)))
        if i == 4:
            # Final two table longitudes share the same shift from the message image.
            other = radians(value("table_lon_deg"))
            results[-1].update(table_slant_error_km=range_error(other),
                               separation_km=dist(ecef(lat, lon, h), ecef(lat, other, h)))
    return results
