"""Physical and counterfactual checks. Simulation result, not proven physically."""
from dataclasses import replace
from pathlib import Path
import csv
import json
import unittest

import models as m
import motion as sim


class ChangingResponse(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report, cls.rows = sim.report()
        cls.c = cls.report["comparison"]
        cls.start = m.plant(*sim.JOINT)

    def test_equal_heat_duty_and_first_law(self):
        heat = self.c["joint"]["measures"]["useful_heat"]
        for variants in self.c["cases"].values():
            for item in variants.values():
                r = item["ledger"]
                self.assertAlmostEqual(r["total_in"],r["useful"]+sum(r["other_outputs"].values()))
                self.assertAlmostEqual(r["measures"]["useful_heat"],heat)
                self.assertAlmostEqual(r["inputs"]["heater"]*.9+r["measures"]["displaced_heat"],heat)
                for slot in r["intervals"]:
                    self.assertAlmostEqual(slot["heat"],heat/2)
                    self.assertGreaterEqual(slot["heater"],0)
                self.assertEqual(r["inputs"]["feed"],22.)
                self.assertLessEqual(r["useful"],r["measures"]["raw"])
                self.assertLessEqual(r["measures"]["raw"],22.)

    def test_heat_cannot_be_reused_twice(self):
        h = self.c["cases"]["heat_only"]
        self.assertAlmostEqual(m.bought(h["heater"]["ledger"]),m.bought(h["plain"]["ledger"]))
        self.assertAlmostEqual(h["feedback"]["vs_joint"]["net_change_same_feed"],-.575)
        x = sim.account(self.start,0.,25.,1.,0.)
        self.assertAlmostEqual(x["inputs"]["heater"],0.)
        self.assertLess(x["measures"]["displaced_heat"],25.)
        self.assertRaises(ValueError,sim.account,self.start,10.,1.,.9,0.)
        self.assertRaises(ValueError,sim.account,self.start,0.,1.,1.1,0.)
        self.assertRaises(ValueError,sim.account,self.start,0.,1.,.9,-1.)

    def test_no_selectivity_control(self):
        q = self.c["cases"]["mixing_only"]
        self.assertAlmostEqual(q["mix_equal"]["ledger"]["useful"],q["AA"]["ledger"]["useful"])
        self.assertAlmostEqual(q["mix_equal"]["vs_joint"]["net_change_same_feed"],q["AB"]["vs_joint"]["net_change_same_feed"]+.02)
        self.assertGreater(q["mix"]["vs_joint"]["net_change_same_feed"],0)
        self.assertLess(q["feedback"]["vs_joint"]["net_change_same_feed"],0)

    def test_fixed_or_reversed(self):
        def net(c,k):
            return self.c["cases"][c][k]["vs_joint"]["net_change_same_feed"]
        self.assertGreater(net("fixed_A","AA"),net("fixed_A","feedback"))
        self.assertAlmostEqual(net("A_then_B","AB"),net("B_then_A","BA"))
        self.assertAlmostEqual(net("A_then_B","AA"),net("A_then_B","BB"))
        self.assertLess(net("B_then_A","AB"),0)
        self.assertGreater(net("early_only","A_off"),net("early_only","AA"))
        self.assertGreater(net("late_only","off_B"),net("late_only","BB"))

    def test_no_oracle_on_delay_or_noise(self):
        for p in (replace(sim.REF,error=0.,lag=1.),replace(sim.REF,error=.5,lag=0.)):
            delayed = sim.evaluate(self.start,"A_then_B","feedback",p)
            self.assertAlmostEqual(delayed["measures"]["raw"],13.7)
            self.assertAlmostEqual(sim.compare(delayed,self.c["joint"])["net_change_same_feed"],-.2)
        ideal = sim.evaluate(self.start,"A_then_B","feedback",replace(sim.REF,error=0.,lag=0.))
        self.assertGreater(ideal["useful"],delayed["useful"])

    def test_same_quantity_and_both_energy_caps(self):
        for variants in self.c["cases"].values():
            for item in variants.values():
                raw = item["ledger"]
                for k in ["joint","separate"]:
                    target = self.c[k]
                    x = item["vs_"+k]
                    self.assertAlmostEqual(x["paid_for_same_fuel"]*raw["useful"],m.bought(raw)*target["useful"])
                    self.assertAlmostEqual(x["total_for_same_fuel"]*raw["useful"],raw["total_in"]*target["useful"])
                    self.assertAlmostEqual(x["fuel_under_both_caps"],min(x["fuel_at_total_budget"],x["fuel_at_purchase_budget"]))
        change = self.c["cases"]["A_then_B"]["feedback"]["vs_joint"]
        self.assertLess(change["fuel_at_purchase_budget"],11.22)
        self.assertGreater(change["fuel_at_total_budget"],11.22)
        self.assertAlmostEqual(change["net_change_same_feed"],.025)

    def test_closed_form_threshold_signs(self):
        for name,fee in [("fixed",0.),("feedback",.075),("staged",.02)]:
            for k in ("joint","separate"):
                ref = self.c[k]
                thresholds = self.c["required_extra_raw"][name]["vs_"+k]
                for kind,gain in thresholds.items():
                    for step in (-.001,.001):
                        x = sim.compare(sim.account(self.start,gain+step,1.,.45,fee),ref)
                        benefit = dict(paid=m.bought(ref)-x["paid_for_same_fuel"],
                                       net=x["net_change_same_feed"],
                                       total=ref["total_in"]-x["total_for_same_fuel"])
                        self.assertGreater(step*benefit[kind],0)

    def test_energy_quality_confounds(self):
        lower = sim.account(self.start,.8,1.,.45,.075,product_share=.75)
        self.assertGreater(lower["measures"]["raw"],self.start["useful"])
        self.assertLess(lower["useful"],self.c["joint"]["useful"])
        self.assertRaises(ValueError,replace,sim.REF,share=1.1)
        self.assertRaises(ValueError,replace,sim.REF,error=-.1)
        for r in self.report["pathways"]:
            if r["origin"]=="infrared" and r["action_time_over_relaxation_time"]>=1:
                self.assertLess(r["net_change_same_feed"],0.)
            if r["origin"]=="acoustic" and not r["distinct_effect"]:
                self.assertAlmostEqual(r["extra_over_mix"],-.30)

    def test_recovery_and_pumping_against_normal_care(self):
        for r in self.report["maintenance"]:
            self.assertAlmostEqual(r["saved"],r["ordinary"]-r["paid"])
            if r["remaining"]==.4:
                self.assertAlmostEqual(r["saved"],-r["additional"])
            self.assertGreater((r["break_even_severity"]-r["remaining"])*r["saved"],0)

    def test_sensitivity_and_repeatability(self):
        self.assertEqual(len(self.rows),2916)
        wins = [x for x in self.rows if x["feedback_minus_best_simple"]>1e-9]
        self.assertEqual({x["response"] for x in wins},{"A_then_B","B_then_A"})
        self.assertEqual(len(wins),120)
        for v in self.report["stress"].values():
            self.assertEqual(v["better"]+v["tie"]+v["worse"],2916)
        p = Path(__file__).resolve().parent
        self.assertEqual(json.loads(json.dumps(self.report)),json.loads((p/"motion_results.json").read_text("utf8")))
        with (p/"motion_cases.csv").open(encoding="utf8",newline="") as f:
            self.assertEqual(list(csv.DictReader(f)),[{k:str(v) for k,v in r.items()} for r in self.rows])


if __name__=="__main__":
    unittest.main()
