"""Recovery, separation and timing checks. Simulation result, not proven physically."""
import csv
import json
from dataclasses import replace
from pathlib import Path
import unittest
import recovery as r
import models as m


class RecoveryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data,cls.menu,cls.held=r.simulate()
        cls.bench=cls.data["bench"]
        cls.rows=cls.bench["equal_basis"]

    def test_account(self):
        for x in self.rows.values():
            a=x["measures"]
            self.assertAlmostEqual(x["inputs"]["feed"],22.)
            self.assertGreater(a["heat_recovered"],0)
            self.assertAlmostEqual(a["oil_formed_g"],330.)
            self.assertLessEqual(a["oil_collected_g"],a["oil_formed_g"])
            self.assertAlmostEqual(a["oil_collected_g"]*.04*.85,x["useful"])
            self.assertAlmostEqual(sum(x["inputs"].values()),sum(x["other_outputs"].values())+x["useful"])
            self.assertAlmostEqual(x["inputs"]["pressure"],x["other_outputs"]["release_loss"])

    def test_fraction_not_new_oil(self):
        x=self.rows["ordinary_release"]
        self.assertAlmostEqual(x["measures"]["oil_collected_g"],323.4)
        self.assertAlmostEqual(x["other_outputs"]["missed_oil"],.264)
        self.assertAlmostEqual(x["useful"],10.9956)
        self.assertAlmostEqual(self.rows["all_collected"]["measures"]["net_vs_reference"],.088)
        self.assertAlmostEqual(self.rows["finer_mixture"]["measures"]["net_vs_reference"],-.209)
        self.assertGreater(self.rows["time_only"]["measures"]["throughput_index"],1)
        self.assertAlmostEqual(self.rows["time_only"]["measures"]["net_vs_reference"],-.11)

    def test_two_break_even_definitions(self):
        ref=self.rows["ordinary_release"]
        for kind,grams in [("net_vs_reference",r.bound()["need_collected_g"]),
                           ("paid",self.bench["extra_g_paid_parity"])]:
            for change in (-.1,.1):
                mat=replace(r.BASE,fraction=.98+(grams+change)/330)
                after=r.run(r.REF,r.DAY,mat,r.TRIAL)
                if kind=="paid":
                    delta=m.bought(ref)-m.bought(after)*ref["useful"]/after["useful"]
                else:
                    delta=after["useful"]-ref["useful"]-m.bought(after)+m.bought(ref)
                self.assertGreater(delta*change,0.)
        self.assertTrue(r.bound(replace(r.BASE,fraction=.995),replace(r.TRIAL,avoided=.03))["impossible_on_recovery_alone"])

    def test_placement_does_not_manufacture_a_curve(self):
        charges=[r.option_energy(p,"lower","whole",1.) for p in ("before","held","released")]
        self.assertEqual(charges,[r.TRIAL]*3)
        self.assertEqual(r.option_energy("normal","off","off",1.),r.Cost())
        self.assertAlmostEqual(r.bound(replace(r.BASE,fraction=1))["max_net_gain"],-.11)

    def test_impossible_energy_and_ordering(self):
        self.assertRaises(ValueError,r.Cost,avoided=.71)
        self.assertRaises(ValueError,r.Material,fraction=1.05)
        self.assertRaises(ValueError,r.Material,formed=.60)
        self.assertRaises(ValueError,r.Material,eligible=-.1)
        self.assertRaises(ValueError,r.run,replace(r.REF,offset=.31),r.DAY)
        self.assertRaises(ValueError,r.run,r.REF,r.DAY,cycle=0.)
        self.assertEqual(len(self.menu),180)
        self.assertTrue(any(q["status"]=="required release omitted" for q in self.menu))
        self.assertTrue(all((q["status"]=="accepted")==("mean_extra_at_zero_response" in q) for q in self.menu))

    def test_splits_and_stability(self):
        self.assertTrue(set(r.sample_scenes("train")).isdisjoint(r.sample_scenes("held_out")))
        self.assertEqual(self.data["designs"]["fixed"]["observation"],"none")
        self.assertEqual(self.data["designs"]["chosen"]["observation"],"early")
        self.assertEqual(len(self.held),96)
        self.assertEqual(self.data["results"]["vs_fixed"]["better"],70)
        self.assertEqual(self.data["results"]["vs_fixed"]["worse"],26)
        self.assertEqual(self.data["challenge"][-1]["worse"],48)
        self.assertGreater(self.data["challenge"][1]["mean"],0)
        self.assertLess(self.data["challenge"][0]["mean"],0)

    def test_cost_interactions_both_signs(self):
        for k,sign in [("duplicated",1),("complementary",-1)]:
            result=self.data["limits"][k]
            self.assertGreater(result["first"]*sign,0)
            self.assertGreater(result["second"]*sign,0)
            self.assertLess(result["both"]*sign,0)

    def test_files_match(self):
        path=Path(__file__).resolve().parent
        self.assertEqual(self.data,json.loads((path/"recovery.json").read_text("utf8")))
        for n,expected in [("proposals.csv",self.menu),("held_out.csv",self.held)]:
            with (path/n).open(encoding="utf8",newline="") as f:
                actual=list(csv.DictReader(f))
            self.assertEqual(len(expected),len(actual))
            for a,e in zip(actual,expected):
                self.assertEqual({k:v for k,v in a.items() if v!=""},{k:str(v) for k,v in e.items()})


if __name__=="__main__":
    unittest.main()
