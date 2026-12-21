"""Regression and adverse-input tests. Run with python3 -m unittest."""
import json
from math import dist, radians
import unittest

from audit import check_ga, check_log
from measurements import (ROOT, BIAS, C, calibrate, delay_us, ecef, epoch,
                          interpolate, orbit, ranging, read)
from pilot import cruise_errors, input_arcs, rounded, run, trajectory


class TestMeasurements(unittest.TestCase):
    def test_log(self):
        frames = read("receptions.csv")
        rows = read("satcom-review.csv")
        result = check_log(frames,rows)
        self.assertEqual(result["shared_times"],1)
        self.assertEqual([c["n"] for c in result["calls"]],[51,29])
        for name, old, new in (("bfo_hz","-2","2"),("bfo_hz","216","21641"),
                               ("bto_us","23000","18400"),("bto_us","","0")):
            with self.subTest(old=old):
                changed = [dict(r) for r in frames]
                next(x for x in changed if x[name]==old)[name]=new
                with self.assertRaises(ValueError):
                    check_log(changed,rows)

    def test_duplicate(self):
        r = read("receptions.csv")
        r[8] = r[7]
        with self.assertRaises(ValueError):
            check_log(r, read("satcom-review.csv"))

    def test_ga(self):
        rows = read("ga-review.csv")
        self.assertEqual(check_ga(rows)["gap_km2"],"23.88")
        next(r for r in rows if r["key"]=="GA_09")["source_or_group"]="Z2L24"
        with self.assertRaises(ValueError):
            check_ga(rows)

    def test_interpolation(self):
        samples=orbit()
        for t,x,v in samples:
            pos,vel=interpolate(samples,t)
            self.assertLess(dist(pos,x),1e-7)
            self.assertLess(dist(vel,v),1e-9)
        with self.assertRaises(ValueError):
            interpolate(samples,samples[-1][0]+1)

    def test_sign_and_units(self):
        sat = orbit()[0][1]
        ac = ecef(0,0,0)
        self.assertEqual(ac,(6378.137,0.,0.))
        raw = BIAS+delay_us(sat,ac)
        self.assertAlmostEqual(ranging(sat,raw),dist(ac,sat))
        self.assertAlmostEqual(ranging(sat,raw+20)-ranging(sat,raw),C*1e-5)
        self.assertAlmostEqual(epoch("2014-03-08T00:00:01Z")-epoch("2014-03-07T23:59:59Z"),2)

    def test_published_calibration(self):
        c = calibrate()
        self.assertEqual(round(c["t3_mean_us"]),-495679)
        self.assertEqual(round(c["t3_peak_km"],1),17.7)
        self.assertLess(c["t3_row_max_delta_km"],.3)
        self.assertEqual(len(c["test_slant_km"]),6)

    def test_geometry_example(self):
        arcs=input_arcs({r["id"]:r for r in read("satcom-review.csv")})
        path=trajectory(arcs,radians(0),450*1.852)
        for p,(_,state,radius,_) in zip(path,arcs):
            self.assertAlmostEqual(dist(ecef(*p,10),state[0]),radius,places=5)
        self.assertLess(max(map(abs,cruise_errors(arcs,path,450*1.852))),7)
        self.assertAlmostEqual(ranging(arcs[-1][1][0],18400),arcs[-1][2])

    def test_reproduces_summary(self):
        data=run()
        self.assertEqual(json.loads(json.dumps(rounded(data))),
                         json.loads((ROOT/"pilot-results.json").read_text(encoding="utf-8")))
        g = data["late_grid"]
        self.assertEqual(g["counts"]["tried"],1066)
        self.assertLess(g["also_within_call_7hz"],g["counts"]["within_7_hz"])
        self.assertLess(g["s13_obs_minus_pred_us"]["max"],0)
        self.assertTrue(data["early_flight"][-1]["flag"])
        self.assertGreater(data["acars"][-1]["separation_km"],11)
