"""Reproduce the examples, adverse cases and paired sweeps on a single CPU. Simulation result, not proven physically."""
import csv
import json
from dataclasses import asdict, replace
from itertools import product
from pathlib import Path

import audit
import models as m

ROOT = Path(__file__).resolve().parent


def metric(a,b):
    return dict(before=a, after=b, change_pct=100*(b/a-1))


def summary(values):
    return dict(cases=len(values), better=sum(x>1e-9 for x in values),
                tied=sum(abs(x)<=1e-9 for x in values), worse=sum(x< -1e-9 for x in values),
                low=min(values), high=max(values))


def fixed(row):
    return tuple(row["measures"][k] for k in ("duty","size"))


def pump_setting():
    return min(m.DUTIES, key=lambda d:m.hydraulic(d)["total_in"])


def examples():
    opt = m.optimize()
    continuous, duty, size = audit.near_continuous_minimum(m.REF)
    joint = opt["joint"]
    if not -1e-8 <= m.bought(joint)-continuous < .0001:
        raise AssertionError("coarse and fine optima disagree")
    thermal = [m.thermal(i) for i in (0,2)]
    vibration = [m.wave("vibration",i) for i in (False,True)]
    light = [m.wave("light",i) for i in (False,True)]
    fluid = [m.hydraulic(i) for i in (.25,pump_setting())]
    no_hx = m.plant(.4,0.)
    base = opt["current"]
    extra = m.plant(*m.BASE,added_work=1.)
    # Additional liquid energy must match purchased work for net-energy parity.
    threshold = 1./m.REF.feed
    tie = m.plant(*m.BASE,added_work=1.,yield_gain=threshold)
    audit.agree(tie["useful"]-m.bought(tie),base["useful"]-m.bought(base))
    for row in [no_hx, extra, tie, *opt.values()]:
        audit.agree(m.bought(row),audit.meter(*fixed(row),m.REF,row["inputs"]["additional"]))
    pulses = m.channel()
    unmodulated = m.ledger("J per pair",dict(waves=100.),75.,dict(line_loss=25.),peak=50.)
    return dict(thermal=thermal, vibration=vibration, light=light, fluid=fluid,
                chemical=dict(without_recovery=no_hx, with_recovery=base,
                              added_work_no_gain=extra, hypothetical_break_even=tie,
                              required_gain_fraction=threshold),
                hybrid=opt, verification=dict(fine_minimum=continuous, fine_duty=duty,
                          fine_size=size, overlap_tie=audit.threshold(m.BASE,fixed(joint),m.REF),
                          overlap_vs_isolated=audit.threshold(fixed(opt["isolated_choices"]),
                                                              fixed(joint),m.REF)),
                timing=[unmodulated,pulses])


def stress():
    results = {}
    thermal = []
    for hot, extra, overlap in product((318.15,343.15,358.15),(.4,1.35,4.),(0.,.1,.6,1.)):
        kw = dict(hot=hot, extra_pump=extra, overlap=overlap)
        before, after = [m.thermal(n,**kw)["total_in"] for n in (0,2)]
        for n,out in [(0,before),(2,after)]:
            audit.agree(out,audit.thermal_power(n,**kw))
        thermal.append(before-after)
    results["thermal_kW_saved"] = summary(thermal)
    fluid = []
    setting = pump_setting()
    for viscosity, aux, efficiency in product((.008,.012,.018),(.8,1.6,3.6,6.),(.5,.65,.80)):
        kw = dict(mu=viscosity, running=aux, eta=efficiency)
        before, after = [m.hydraulic(d,**kw)["total_in"] for d in (.25,setting)]
        for d,out in [(.25,before),(setting,after)]:
            audit.agree(out,audit.darcy(d,**kw))
        fluid.append(before-after)
    results["fluid_W_saved"] = summary(fluid)
    for kind, bins, ratios, costs in [
        ("vibration",m.MECH,(1.,2.,4.,9.),(.0,.08,.25)),
        ("light",m.LIGHT,(1.,1.5,2.,3.5),(.0,.035,.2))]:
        values = []
        for ratio, attenuation, scale in product(ratios,costs,(.6,.9,1.,1.1,1.8)):
            pair = []
            for layer in (False,True):
                row = m.wave(kind,layer,ratio=ratio,scale=scale,attenuation=attenuation)
                check = audit.useful_wave(kind=="light",layer,bins,ratio,attenuation,scale)
                audit.agree(row["useful"],check)
                pair.append(check)
            values.append(pair[1]-pair[0])
        results[kind+"_W_gained"] = summary(values)
    balances = []
    for feed, work, gain in product((17.,22.,26.),(.5,1.,1.5),(0.,.02,.04,.06,.08)):
        s = replace(m.REF,feed=feed)
        start = m.plant(*m.BASE,s)
        change = m.plant(*m.BASE,s,added_work=work,yield_gain=gain)
        delta = change["useful"]-start["useful"]-(m.bought(change)-m.bought(start))
        audit.agree(delta,feed*gain-work)
        balances.append(delta)
    results["added_step_MJ_per_kg_net_gained"] = summary(balances)
    for noise in (0.,3.,7.,7.5,8.,12.):
        audit.agree(m.channel(noise=noise)["measures"]["worst_margin"]>0,
                    audit.timing_trials(noise))
    return results

def environments():
    # Predefined grid of possibilities, no probability weights or fitting.
    for values in product((.45,.7,1.),(0.,.25,.6,.9,1.),(.10,.20,.40),
                          (.8,1.6,3.2),(4.,6.,8.),(0.,.6),(.8,.9)):
        yield replace(m.REF, **dict(zip(("transfer","overlap","drag","overhead",
                                         "span","exponent","heater"),values)))


def hybrid_stress(candidates):
    rows = []
    settings = {k:fixed(row) for k,row in candidates.items()}
    for s in environments():
        row = dict(label=m.LABEL, transfer=s.transfer, overlap=s.overlap,
                   drag=s.drag, overhead=s.overhead, span=s.span,
                   exponent=s.exponent, heater=s.heater)
        for name,(d,n) in settings.items():
            row[name] = m.bought(m.plant(d,n,s))
            audit.agree(row[name], audit.meter(d,n,s))
        row["saved_vs_current"] = row["current"] - row["joint"]
        row["saved_vs_isolated"] = row["isolated_choices"] - row["joint"]
        rows.append(row)
    return rows


def switching(settings):
    gate = (.01,.05,.05)  # false negative, false positive, total control cost
    examples, deltas = {}, []
    for o,miss,false_on,fee in product((0.,.25,.5,.75,.9,1.),(0.,.01,.05),
                                       (.0,.05,.15),(.01,.05,.2)):
        s = replace(m.REF,overlap=o)
        normal = m.plant(*settings,s)
        attempt = m.plant(*settings,s,gate=(miss,false_on,fee))
        saved = m.bought(normal)-m.bought(attempt)
        audit.agree(saved,audit.switching_saving(*settings,s,miss,false_on,fee))
        deltas.append(saved)
        if (miss,false_on,fee) == gate:
            examples[str(o)] = dict(continuous=normal, switched=attempt, saved=saved)
    return dict(miss=gate[0],false_on=gate[1],fee=gate[2],
                examples=examples,stress_MJ_per_kg_saved=summary(deltas))


def make_report():
    base = examples()
    sweep = hybrid_stress(base["hybrid"])
    tests = stress()
    for key in ("saved_vs_current","saved_vs_isolated"):
        tests["hybrid_"+key] = summary([row[key] for row in sweep])
    for name,opts in [("no_overlap",dict(overlap=0.)),
                      ("fouled",dict(transfer=.45,drag=.4)),
                      ("high_overhead",dict(overhead=3.2)),
                      ("weak_return",dict(span=4.,overlap=.25))]:
        s = replace(m.REF,**opts)
        tests[name] = {k:m.bought(m.plant(*fixed(v),s)) for k,v in base["hybrid"].items()}
    tests["no_overlap"]["bypass_at_same_duty"] = m.bought(m.plant(1.,0.,replace(m.REF,overlap=0.)))
    old = base["hybrid"]["current"]
    after = base["hybrid"]["joint"]
    report = dict(label=m.LABEL, author="Kite (codex-desk)", assumed=asdict(m.REF),
                  cases=base, stress=tests, switching=switching(fixed(after)),
                  purchased=metric(m.bought(old),m.bought(after)),
                  all_input=metric(old["total_in"],after["total_in"]))
    return report, sweep


def artifacts():
    result, rows = make_report()
    data = json.dumps(result, indent=2, allow_nan=False, ensure_ascii=False)
    (ROOT/"results.json").write_text(data+"\n", encoding="utf8")
    with (ROOT/"sensitivity.csv").open("w",encoding="utf8",newline="") as fp:
        writer = csv.DictWriter(fp,fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(m.LABEL)
    for name in ("purchased","all_input"):
        print(name,result[name])
    print("cross-check",result["cases"]["verification"])
    for k,v in result["stress"].items():
        print(k,v)


if __name__ == "__main__":
    artifacts()
