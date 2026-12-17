"""Boundary, conservation and independent-check tests. Simulation result, not proven physically."""
import csv
import json
from dataclasses import replace
from math import pi, sqrt, nan, inf
from pathlib import Path
import unittest

import audit
import models as m
import run


class EnergyChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report, cls.rows = run.make_report()
        cls.cases = cls.report["cases"]

    def test_no_energy_can_appear(self):
        for kw in [dict(output=11.,other={}),dict(output=7.,other={"unseen":-1.}),
                   dict(output=7.,other={"wrong":2.}),dict(output=nan,other={})]:
            self.assertRaises(ValueError,m.ledger,"W",{"source":10.},**kw)

    def test_all_published_ledgers(self):
        def walk(obj):
            if isinstance(obj,dict):
                if "other_outputs" in obj:
                    yield obj
                for part in obj.values():
                    yield from walk(part)
            elif isinstance(obj,list):
                for part in obj:
                    yield from walk(part)
        rows = list(walk(self.report))
        self.assertGreaterEqual(len(rows),31)
        for r in rows:
            self.assertAlmostEqual(sum(r["inputs"].values()),r["useful"]+sum(r["other_outputs"].values()))
            self.assertTrue(0 <= r["efficiency"] <= 1)
            self.assertLess(abs(r["residual"]),1e-10)

    def test_hot_to_cold_only(self):
        for n in (0.,.01,.4,2.,10.,1e6):
            x = m.thermal(n)["measures"]
            self.assertGreaterEqual(x["remaining_gap"],5.-1e-10)
            self.assertLessEqual(x["recovered"],45.+1e-10)
            self.assertGreaterEqual(x["exergy_destroyed"],0)
            self.assertAlmostEqual(x["drain"],audit.residual_heat(50.,n,.1))
        self.assertEqual(m.thermal(2,overlap=0)["measures"]["recovered"],0.)
        self.assertRaises(ValueError,m.thermal,2.,hot=290.)
        self.assertRaises(ValueError,m.thermal,2.,gap=60.)
        self.assertRaises(ValueError,m.thermal,2.,heater=1.01)

    def test_wave_passivity_and_phase(self):
        for r in (.1,1.,2.,3.5,9.,50.):
            for j in range(101):
                phase = pi*j/50
                t = m.transmission(r,phase)
                self.assertTrue(0 <= t <= 1)
                self.assertAlmostEqual(t,audit.fresnel(r,phase))
            self.assertAlmostEqual(m.transmission(r,pi/2),1.)
            self.assertAlmostEqual(m.transmission(r,pi),4*r/(1+r)**2)

    def test_matched_media_need_no_extra_layer(self):
        for k in ("vibration","light"):
            self.assertGreater(m.wave(k,False,ratio=1)["useful"],m.wave(k,True,ratio=1)["useful"])

    def test_no_ideal_photon_tricks(self):
        self.assertEqual(m.wave("light",True,spectrum=((.8,1.),))["useful"],0.)
        for kwargs in [dict(voltage=1.3),dict(collection=1.1),dict(spectrum=((1.5,1.5),)),
                       dict(attenuation=-.1),dict(scale=inf)]:
            self.assertRaises(ValueError,m.wave,"light",True,**kwargs)

    def test_fluid_holds_service_constant(self):
        a,b = self.cases["fluid"]
        self.assertAlmostEqual(a["useful"],b["useful"])
        self.assertAlmostEqual(a["measures"]["volume_litres_hour"],144.)
        optimum = sqrt(128*.012*100*.00004**2/(pi*.02**4*.65*1.6))
        self.assertAlmostEqual(optimum,b["measures"]["duty"],delta=.005)
        self.assertEqual(b["measures"]["duty"],.69)
        self.assertLessEqual(audit.darcy(optimum),b["total_in"])
        self.assertRaises(ValueError,m.hydraulic,.01)
        self.assertRaises(ValueError,m.hydraulic,1.,eta=1.01)

    def test_no_free_yield(self):
        self.assertRaises(ValueError,m.plant,.4,1.,yield_gain=.10)
        self.assertRaises(ValueError,m.plant,.4,1.,added_work=1.,yield_gain=.41)
        self.assertRaises(ValueError,m.plant,.4,1.,added_work=-1.)
        self.assertRaises(ValueError,replace,m.REF,transfer=1.1)
        self.assertRaises(ValueError,replace,m.REF,drag=-.1)
        self.assertRaises(ValueError,replace,m.REF,feed=0.)
        ex = self.cases["chemical"]
        base = ex["with_recovery"]
        self.assertAlmostEqual(m.bought(ex["added_work_no_gain"]),m.bought(base)+1.)
        self.assertAlmostEqual(ex["hypothetical_break_even"]["useful"],base["useful"]+1.)

    def test_equal_work_and_grid(self):
        hybrid = self.cases["hybrid"]
        for row in hybrid.values():
            self.assertAlmostEqual(row["useful"],13.2)
            self.assertAlmostEqual(row["inputs"]["feed"],22.)
            self.assertLessEqual(m.bought(hybrid["joint"]),m.bought(row))
        self.assertLess(abs(self.cases["verification"]["fine_minimum"]-m.bought(hybrid["joint"])),.0001)

    def test_no_heat_recovery_when_staggered(self):
        s = replace(m.REF,overlap=0.)
        self.assertEqual(m.plant(.4,6,s)["measures"]["recovered"],0.)
        self.assertEqual(audit.size_for_time(.4,s),0.)
        self.assertEqual(m.plant(1.,5,replace(m.REF,transfer=0))["measures"]["recovered"],0.)
        self.assertEqual(audit.size_for_time(1.,replace(m.REF,transfer=0)),0.)

    def test_both_break_even_points_change_sign(self):
        for key,other in (("overlap_tie","current"),("overlap_vs_isolated","isolated_choices")):
            threshold = self.cases["verification"][key]
            pair = [run.fixed(self.cases["hybrid"][k]) for k in (other,"joint")]
            for delta in (-.01,0.,.01):
                a,b = [m.bought(m.plant(*p,replace(m.REF,overlap=threshold+delta))) for p in pair]
                if delta == 0:
                    self.assertAlmostEqual(a,b)
                else:
                    self.assertGreater((a-b)*delta,0)

    def test_sensitivity_keeps_defeats(self):
        self.assertEqual(len(self.rows),1620)
        for stat in self.report["stress"].values():
            if "cases" in stat:
                self.assertGreater(stat["better"],0)
                self.assertGreater(stat["worse"],0)
                self.assertEqual(stat["cases"],stat["better"]+stat["worse"]+stat["tied"])

    def test_controls_are_charged(self):
        self.assertRaises(ValueError,m.plant,1.,4.,gate=(0,0,0))
        self.assertRaises(ValueError,m.plant,1.,4.,gate=(1.1,0,.05))
        vals = self.report["switching"]["examples"]
        self.assertGreater(vals["0.5"]["saved"],0.)
        self.assertLess(vals["0.9"]["saved"],0.)
        self.assertTrue(audit.timing_trials(7))
        self.assertFalse(audit.timing_trials(7.5))
        a,b = self.cases["timing"]
        self.assertEqual(a["useful"],b["useful"])
        self.assertGreater(b["total_in"],a["total_in"])

    def test_published_results_reproduce(self):
        root = Path(__file__).resolve().parent
        self.assertEqual(self.report,json.loads((root/"results.json").read_text("utf8")))
        with (root/"sensitivity.csv").open(encoding="utf8",newline="") as stream:
            self.assertEqual(list(csv.DictReader(stream)),[{k:str(v) for k,v in r.items()} for r in self.rows])


if __name__ == "__main__":
    unittest.main()
