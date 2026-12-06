# Safety signal v5 backtest — Fort Wayne, December 5, 2026

## 1. Summary

- **Established —** The history contains 133 entries, including one exact duplicate. The comparison uses the levels actually recorded. The merged v4 document was a draft.
- **Hypothesis —** Under the replay rules below, v5 gives **65 AWARE and 68 PREPARE** readings. It gives Fort Wayne **zero READY, PRIORITY SHIFT or ACT** readings.
- **Established —** The digits match **1 of 133 times, or 0.75%**. V5 is lower on the other 132. The scales assign different actions to the same digits.
- **Established —** The live signal recorded 90 readings at 4 and two at 5. Both 5s came from the same one-mile Peoria evacuation.
- **Hypothesis —** Peoria warranted **PREPARE for Fort Wayne travelers and contacts**, and **ACT for people covered by the evacuation order**. The all-clear ended the Fort Wayne preparation at the first check that recorded it.
- **Hypothesis —** The clearest missed opportunity was coverage of local service failures. The nearly week-long Rochester, Indiana, communications outage first appears after restoration.
- **Established —** The inspected phone sender uses HTTPS. Its request carries no publisher credential or signed alert.
- **Hypothesis —** Give stale checks their own notice. Keep the news reader outside the process that signs and sends alerts.

## 2. Per-check replay

**Established —** Times are Eastern in 2026. The table uses the log timestamp and file order, including both Nov 27 15:50 entries. Each replay uses that entry and earlier entries only. Source links identify the local records used. [Live history](<C:/Users/lilli/AI-Shared/state/safety-signal.md>) · [V5 proposal](<C:/Users/lilli/AI-Shared/projects/safety-signal-page/SCALE-V5-PROPOSED-2026-12-05.md>) · [Live rules](<C:/Users/lilli/AI-Shared/tools/safety_signal.py:1>) · [Merged v4 draft](<C:/Users/lilli/AI-Shared/projects/safety-signal-page/SCALE-V4-MERGED.md>)

**Hypothesis —** The v5 rating and the five tracks are replay judgments. The proposal leaves room for judgment, especially at 2. I used **1 AWARE** for background, disputed claims, and events with no useful action for the intended audience. I used **2 PREPARE** for a named, reversible check with a plausible benefit. That includes service users, travelers, and a short fuel check after credible new damage to an important supply route. Where the action is scoped, it applies to the people named. The clock starts with the underlying event or the first usable status when the event time is unknown. Repeated coverage does not restart it.

**Evidence key —** **E** means *established in the replay record*, such as a named authority’s recorded order or operational observation. **R** means *reported*. **D** means *disputed*. **H** means *hypothesis*. These grades do not imply fresh outside verification. Severity describes the hazard in the note. Geography describes its reach to the Fort Wayne audience. For AWARE, “Next check” is a review time.

| # | Date ET | Old | V5 | Severity | Evidence | Geography | Action | Window | Note |
|---:|---|---:|---:|---|---|---|---|---|---|
| 1 | 11/01 13:59 | 1 | 1 | Mod | R | World | Watch | Next check | Oct 31 Iranian readiness order. |
| 2 | 11/03 13:15 | 2 | 1 | Mod | R | World | Watch | Next check | Europe targets and Gulf fire. Indiana order addresses fuel costs. |
| 3 | 11/03 13:20 | 3 | 1 | Mod | R | World | Watch | Next check | Saudi/Oman tanker strikes fit the shipping campaign. |
| 4 | 11/03 13:55 | 2 | 1 | Mod | R | World | Watch | Next check | Live reading restores the shipping baseline. |
| 5 | 11/03 16:01 | 2 | 1 | Mod | R | World | Watch | Next check | Direct fire stays near Hormuz. Indiana gas is falling. |
| 6 | 11/03 18:30 | 3 | 1 | High | D | World | Watch | Next check | First Israeli chemical-use warning reported by the NYT. |
| 7 | 11/03 20:11 | 3 | 1 | High | D | World | Watch | Next check | Same warning. No recorded protective guidance. |
| 8 | 11/04 08:04 | 3 | 1 | High | D | World | Watch | Next check | Same warning. Claimed tanker losses lack verification. |
| 9 | 11/04 12:02 | 3 | 1 | High | D | World | Watch | Next check | Same warning. Indiana pump-price jump is a separate report. |
| 10 | 11/04 16:04 | 3 | 1 | Mod | R | World | Watch | Next check | Reported airlift and strike planning concern the Gulf. |
| 11 | 11/04 20:06 | 3 | 1 | High | D | World | Watch | Next check | Same chemical claim. Gas-tax relief is extended in the log. |
| 12 | 11/05 08:12 | 3 | 1 | Mod | R | World | Watch | Next check | Reported Nov 4 strike window passes without a major campaign. |
| 13 | 11/05 12:10 | 3 | 1 | Mod | E | World | Watch | Next check | Maritime authority reports a Qatar-area tanker hit. |
| 14 | 11/05 16:04 | 3 | 1 | Mod | R | World | Watch | Next check | Jerusalem school exposure reported as a cleaner accident. |
| 15 | 11/05 20:14 | 3 | 1 | Mod | R | World | Watch | Next check | Claimed Riyadh airport strike lacks confirmation. |
| 16 | 11/06 08:19 | 3 | 1 | High | D | World | Watch | Next check | Iran denies the Nov 3 chemical claim. |
| 17 | 11/06 12:23 | 3 | 1 | High | R | World | Watch | Next check | Fatal Nov 4 tanker incident reported again with a casualty. |
| 18 | 11/06 16:09 | 3 | 1 | Mod | R | World | Watch | Next check | Strike deliberations continue. |
| 19 | 11/06 20:07 | 3 | 1 | Mod | R | World | Watch | Next check | Gulf exchanges and Saudi intercepts remain overseas. |
| 20 | 11/07 16:08 | 3 | 1 | Mod | R | World | Watch | Next check | Iran says it lifted its missile-range limit. |
| 21 | 11/07 20:11 | 3 | 1 | High | R | World | Watch | Next check | Houthi claims name Saudi oil sites. Damage is unverified. |
| 22 | 11/08 08:10 | 3 | 1 | Mod | E | World | Watch | Next check | Saudi ministry confirms debris damage to an Aramco office tower. |
| 23 | 11/08 12:05 | 3 | 1 | Mod | E | World | Watch | Next check | Same office damage. No oil-service loss in the check. |
| 24 | 11/08 16:06 | 3 | 1 | High | R | World | Watch | Next check | Abqaiq fire claim remains unverified. |
| 25 | 11/08 20:03 | 3 | 1 | Mod | R | World | Watch | Next check | Fake overseas emergency-app alerts are flagged as a hoax. |
| 26 | 11/09 08:05 | 3 | 1 | Mod | E | World | Watch | Next check | Earlier office damage persists in the story. Oil is easing. |
| 27 | 11/09 12:06 | 3 | 2 | Mod | R | Fuel link | Check fuel | Within 72 h | Reported Saudi pipeline fire creates a short supply watch. |
| 28 | 11/09 16:06 | 3 | 2 | Mod | R | Fuel link | Check fuel | Same window | Same pipeline fire. Indiana prices are falling. |
| 29 | 11/09 20:04 | 3 | 2 | Mod | R | Fuel link | Check fuel | Same window | Report of a limited pipeline fire says operations continued. |
| 30 | 11/10 07:54 | 3 | 2 | Mod | R | Fuel link | Check fuel | Same window | Pipeline watch carries. French and U.S. fridge incidents are older. |
| 31 | 11/10 11:55 | 3 | 2 | Mod | R | Fuel link | Check fuel | Same window | UK tanker relocation has scope abroad. U.S. fridge attribution is open. |
| 32 | 11/10 15:55 | 3 | 2 | Mod | R | Fuel link | Check fuel | Same window | Foreign cyber attribution adds context. Fuel watch carries. |
| 33 | 11/10 19:56 | 3 | 2 | Mod | R | Fuel link | Check fuel | Same window | Fairford plot was foiled. Fort Wayne crash outage is a local item. |
| 34 | 11/11 07:50 | 4 | 2 | High | E/R | U.S. | Check contacts | Within 72 h | Treasury confirms Bessent’s move. Plot scope and timing are reported. |
| 35 | 11/11 11:57 | 3 | 2 | High | E/R | U.S. | Check contacts | Same window | Jaron lowers live level. Indictment covers specific plots. |
| 36 | 11/11 15:54 | 3 | 2 | High | R | U.S. | Check contacts | Same window | Protective move carries. Oman navigation-site strike is first reported. |
| 37 | 11/11 19:48 | 3 | 2 | High | R | U.S. | Check contacts | Same window | Broader Iranian targeting statements add no local instruction. |
| 38 | 11/12 07:51 | 3 | 2 | High | R | U.S. | Check contacts | Same window | Carrier movement and Qatar withdrawal concern overseas exposure. |
| 39 | 11/12 11:53 | 3 | 2 | High | R | U.S. | Check contacts | Same window | Talks reportedly stall. The domestic protective-action basis carries. |
| 40 | 11/12 15:54 | 3 | 2 | High | D | U.S. | Check contacts | Same window | Saudi hits are claims. CENTCOM disputes separate posture reporting. |
| 41 | 11/12 19:55 | 3 | 2 | High | D | U.S. | Check contacts | Same window | Contradictory strike talk gives no Fort Wayne deadline. |
| 42 | 11/13 07:52 | 3 | 2 | High | R | U.S. | Check contacts | Same window | Claimed Bahrain radar kill is unverified. Prior contact check carries. |
| 43 | 11/13 11:57 | 4 | 2 | High | E/R | U.S. | Check contacts | Same window | Water story covers summer incidents. CENTCOM disputes the radar hit. |
| 44 | 11/13 15:56 | 4 | 2 | High | R | U.S. | Check contacts | Same window | Main water incident dated July 26–28. No new local failure is in the check. |
| 45 | 11/13 19:52 | 4 | 2 | High | E/D | U.S. | Verify flights | Before travel | National ground stop is real in the record. Cause and lift status are open. |
| 46 | 11/14 07:57 | 5 | 2 | High | E | Peoria area | Check route/contacts | Now if exposed | One-mile evacuation and active search, about 230 miles away. |
| 47 | 11/14 11:47 | 5 | 2 | High | E | Peoria area | Check route/contacts | Now if exposed | Same order and search. No Indiana order recorded. |
| 48 | 11/14 15:50 | 4 | 1 | High | E | Peoria area | Stand down | This check | Order lifted. Search reports no other item of concern. |
| 49 | 11/14 19:56 | 4 | 1 | Mod | E/D | Peoria area | Watch | Next check | All-clear holds. Live review ages out the Nov 3 chemical claim. |
| 50 | 11/15 07:53 | 4 | 1 | High | R | U.S. | Watch | Next check | Israel Hayom plot lacks a confirmed U.S. action window. |
| 51 | 11/15 11:48 | 4 | 1 | High | E/R | U.S. | Watch | Next check | FBI confirms the Peoria device. The evacuation remains lifted. |
| 52 | 11/15 15:55 | 4 | 1 | High | D | U.S. | Watch | Next check | Bessent’s confirmation of his move does not verify the separate drone plot. |
| 53 | 11/15 19:48 | 4 | 1 | High | R | U.S. | Watch | Next check | DHS describes aspirational threats. Specific plot remains unconfirmed. |
| 54 | 11/16 07:53 | 4 | 1 | High | R | U.S. | Watch | Next check | Same plot and Peoria investigation. No renewed order. |
| 55 | 11/16 11:54 | 4 | 1 | Mod | D | U.S. | Watch | Next check | Peoria custody and arrest descriptions differ. |
| 56 | 11/16 15:54 | 4 | 1 | Mod | R | U.S. | Watch | Next check | Peoria mayor says suspect in custody. Earlier Indy outage was restored. |
| 57 | 11/16 19:50 | 4 | 1 | High | D | U.S. | Watch | Next check | Iran denies drone plot. The next day’s EAS item is a scheduled test. |
| 58 | 11/17 07:57 | 4 | 1 | High | D | U.S. | Watch | Next check | Nov 16 CNN report describes DC-focused planning with disputed credibility. |
| 59 | 11/17 11:48 | 4 | 1 | High | D | U.S. | Watch | Next check | Same DC report. Follow-up does not establish imminence. |
| 60 | 11/17 15:56 | 4 | 1 | High | D | U.S. | Watch | Next check | Same DC report. Confirmed Gulf exchange stays abroad. |
| 61 | 11/17 19:59 | 4 | 1 | High | D | U.S. | Watch | Next check | DC claim carries. Kuwait intercept report is a separate event. |
| 62 | 11/18 07:49 | 4 | 1 | High | D | U.S. | Watch | Next check | DC planning remains disputed. Kuwait reports interceptions. |
| 63 | 11/18 11:54 | 4 | 1 | High | E/R | U.S. | Watch | Next check | Hearing confirms general targeting concern. Local impact remains unverified. |
| 64 | 11/18 15:53 | 4 | 1 | High | R | U.S. | Watch | Next check | Hearing and plot reporting add no household action deadline. |
| 65 | 11/18 19:57 | 4 | 1 | High | D | U.S. | Watch | Next check | Officials call planning aspirational. FAA router issue is cited. |
| 66 | 11/19 07:56 | 4 | 1 | High | D | U.S. | Watch | Next check | New official statements leave chemical capability claims unresolved. |
| 67 | 11/19 11:55 | 4 | 1 | High | D | U.S. | Watch | Next check | Protective-gear planning applies overseas. DC claim remains disputed. |
| 68 | 11/19 15:53 | 4 | 1 | Mod | E | U.S. | Watch | Next check | Vendor breach affects marketing data. Payment systems stayed up. |
| 69 | 11/19 19:49 | 4 | 1 | Mod | E | U.S. | Watch | Next check | Same vendor breach. Its link to outages is unestablished. |
| 70 | 11/20 07:55 | 4 | 1 | Mod | R | U.S. | Watch | Next check | FAA router flooding reported. Final cause is still open at this check. |
| 71 | 11/20 11:56 | 4 | 2 | Mod | R | U.S. | Check farm-office access | Within 24 h if affected | USDA aid systems are reported down. Detection is dated Nov 16 here. |
| 72 | 11/20 15:55 | 4 | 2 | Mod | R | U.S. | Check farm-office access | While affected | USDA service remains impaired. NSA outage has a reported patch cause. |
| 73 | 11/20 19:51 | 4 | 2 | Mod | R | U.S. | Check farm-office access | While affected | Farm payment and loan disruption remains the actionable item. |
| 74 | 11/21 07:50 | 4 | 2 | Mod | R | U.S. | Check farm-office access | While affected | Reported FBI database breach adds no verified local service loss. |
| 75 | 11/21 11:49 | 4 | 2 | Mod | E/R | U.S. | Check farm-office access | While affected | Illinois dam attempt was blocked. Aviation notice names no specific plot. |
| 76 | 11/21 15:49 | 4 | 2 | Mod | E/R | U.S. | Check farm-office access | While affected | Dam remains operational. Bahrain reports overseas industrial damage. |
| 77 | 11/21 19:49 | 4 | 2 | Mod | R | U.S. | Check farm-office access | While affected | USDA systems still reported affected. |
| 78 | 11/22 07:48 | 4 | 2 | Mod | R | U.S. | Check farm-office access | Recheck status | Recent farm disruption carries. National outage attribution remains open. |
| 79 | 11/22 11:52 | 4 | 2 | Mod | R | U.S. | Check farm-office access | Recheck status | Bahrain strike posts repeat the Nov 21 event. |
| 80 | 11/22 15:50 | 4 | 2 | Mod | R | U.S. | Check farm-office access | Recheck status | Claimed Rabigh refinery hit lacks damage confirmation. |
| 81 | 11/22 19:55 | 4 | 2 | Mod | R | U.S. | Check farm-office access | Recheck status | More outlets repeat Rabigh claim. No new proof of damage. |
| 82 | 11/23 07:55 | 4 | 2 | High | R | U.S. | Check farm-office access | Recheck status | Satellite claim is serious. It adds no verified action clock. |
| 83 | 11/23 11:48 | 4 | 2 | Mod | R | U.S. | Check farm-office access | Recheck status | USDA report repeats. An earlier outage does not become fresh on disclosure. |
| 84 | 11/23 15:51 | 4 | 2 | Mod | R | Fort Wayne | Check power/contacts | This check | About 2,000 reported out in NE Fort Wayne. |
| 85 | 11/23 19:53 | 4 | 1 | High | R | U.S. | Watch | Next check | Shipping cyber probe is coastal. O’Hare stop has a staffing explanation. |
| 86 | 11/24 07:55 | 4 | 1 | High | D | U.S. | Watch | Next check | Ship probe and disputed satellite warning give no local deadline. |
| 87 | 11/24 11:52 | 4 | 1 | High | R | U.S. | Watch | Next check | Coast Guard boardings merit a maritime note. No local supply loss is shown. |
| 88 | 11/24 15:52 | 4 | 1 | Mod | E | U.S. | Watch | Next check | CIA/ODNI breach concerns an unclassified system. |
| 89 | 11/24 19:48 | 4 | 1 | High | R | Indiana | Watch | Next check | Rochester first-responder communications outage first appears as restored. |
| 90 | 11/25 07:48 | 4 | 2 | Mod | E | U.S. | Verify filing channel | Before filing | FinCEN discloses offline systems and deadline relief. |
| 91 | 11/25 11:50 | 4 | 2 | Mod | E/R | U.S. | Check filing/fuel | Before filing / 72 h | Imagery and a Reuters source bolster Ras Tanura report. Iowa order is site-specific. |
| 92 | 11/25 15:48 | 4 | 2 | Mod | E/R | U.S. | Check filing/fuel | Same windows | Jazan port damage adds fuel context. Breach dates do not prove a common actor. |
| 93 | 11/25 19:52 | 4 | 2 | Mod | R | U.S. | Check filing/fuel | Same windows | Named plot and refinery coverage repeat. No Indiana shortage shown. |
| 94 | 11/26 07:49 | 4 | 2 | Mod | E/R | U.S. | Check filing/fuel | Same windows | FinCEN is open in the log. Iowa item is planned disposal. |
| 95 | 11/26 11:51 | 4 | 2 | Mod | R | U.S. | Check filing/fuel | Same windows | FinCEN is still offline in the record. Kuwait deaths concern overseas exposure. |
| 96 | 11/26 15:49 | 4 | 2 | Mod | R | U.S. | Check filing/fuel | Same windows | Scattered Indiana outages show no regional service failure. |
| 97 | 11/26 19:55 | 4 | 2 | Mod | R | Fuel link | Check fuel | Same fuel window | Jazan refinery operations reportedly pause. LaGuardia tip is unconfirmed. |
| 98 | 11/27 07:57 | 4 | 2 | Mod | R | Fuel link | Check fuel | Same fuel window | Cloud One disclosure shows no confirmed loss of air-defense service. |
| 99 | 11/27 11:54 | 4 | 2 | Mod | R | Fuel link | Check fuel | Same fuel window | State-media video names U.S. companies. It adds no operational proof. |
| 100 | 11/27 15:50 | 4 | 2 | Mod | R | Fuel link | Check fuel | Same fuel window | Jazan and Ras Tanura carry. Tanker recapture remains a claim. |
| 101 | 11/27 15:50 | 4 | 2 | Mod | R | Fuel link | Check fuel | Same fuel window | Exact duplicate of #100. No new evidence or clock. |
| 102 | 11/27 19:55 | 4 | 2 | Mod | R | Fuel link | Check fuel | Same fuel window | Refinery watch carries. Cloud One remains unconfirmed by the Air Force in the check. |
| 103 | 11/28 07:48 | 4 | 2 | Mod | R | Indiana | Verify bank handoff | Next banking need | Evansville bank closes. Successor takes insured deposits. |
| 104 | 11/28 11:52 | 4 | 1 | Mod | R | U.S. | Watch | Next check | Bank transfer holds in the record. Short refinery window ends. |
| 105 | 11/28 15:54 | 4 | 1 | Mod | R | U.S. | Watch | Next check | No fresh household impact. Cyber response plan may be a draft. |
| 106 | 11/28 19:51 | 4 | 1 | Mod | R | U.S. | Watch | Next check | College Board item describes data exposure at this point. |
| 107 | 11/29 07:57 | 4 | 1 | Mod | R | Fuel link | Watch | Next check | Reported Saudi intercepts and threats add no verified export interruption. |
| 108 | 11/29 11:50 | 4 | 2 | Mod | E/R | U.S. | Check aid deadline | Before filing | College Board confirms a halt to its financial-aid service in the log. |
| 109 | 11/29 15:50 | 4 | 2 | Mod | R | U.S. | Check aid deadline | Before filing | Aid-service issue carries. Wire item repeats the DC report. |
| 110 | 11/29 19:47 | 4 | 2 | Mod | R | U.S. | Check aid deadline | Before filing | Saudi gas-plant claims lack damage confirmation. |
| 111 | 11/30 07:50 | 4 | 2 | Mod | R | U.S. | Check aid deadline | Before filing | CSS Profile is still listed offline. Saudi shelter notices apply there. |
| 112 | 11/30 11:52 | 4 | 2 | Mod | R | U.S. | Check aid deadline | Before filing | Disruption continues in the check. Cloud One event predates disclosure. |
| 113 | 11/30 15:56 | 4 | 2 | Mod | R | U.S. | Check aid deadline | Recheck status | Prior aid-service status carries. Saudi gas-site fire is limited. |
| 114 | 11/30 19:50 | 4 | 2 | Mod | R | U.S. | Check aid deadline | Recheck status | Same service basis. Claimed port and gas hits lack confirmation. |
| 115 | 12/01 07:48 | 4 | 2 | Mod | R | U.S. | Check aid deadline | Before filing | Applications are still reported offline. Federal cyber campaign adds context. |
| 116 | 12/01 11:55 | 4 | 2 | Mod | R | U.S. | Check aid deadline | Recheck status | Revised threats and government cyber guidance add no household order. |
| 117 | 12/01 15:55 | 4 | 2 | Mod | D/R | U.S. | Check aid deadline | Recheck status | U.S. official disputes new tanker claims. Aid-service issue carries. |
| 118 | 12/01 19:49 | 4 | 2 | Mod | R | Cook County | Verify filing route | Before deadline | Courts are reported paper-only. USDA remains partly unrestored. |
| 119 | 12/02 07:52 | 4 | 2 | Mod | R | Cook County | Check filing/aid access | Before deadline | Court workaround carries. CSS Profile still down. Indy outage had restored. |
| 120 | 12/02 11:53 | 4 | 2 | Mod | R | U.S. | Check aid deadline | Recheck status | Prior CSS status carries. Embassy warnings concern Kuwait and Bahrain. |
| 121 | 12/02 15:56 | 4 | 2 | Mod | R | U.S. | Check aid deadline | Recheck status | New imagery concerns the Nov 29 gas-plant claim. Bank login issue is a candidate. |
| 122 | 12/02 19:48 | 4 | 2 | Mod | R | U.S. | Check aid deadline | Recheck status | Bank outage has no verified cause. Aid-service freshness window still open. |
| 123 | 12/03 07:49 | 4 | 2 | Mod | R | U.S. | Check aid deadline | Recheck this morning | Last CSS outage status is still within 24 hours. New breach concerns records. |
| 124 | 12/03 11:51 | 4 | 1 | High | D/R | U.S. | Watch | Next check | CSS freshness expires. Pentagon data exposure and DC park closures warrant scoped notes. |
| 125 | 12/03 15:47 | 4 | 1 | High | D | U.S. | Watch | Next check | Chemical claims remain disputed. Saudi infrastructure hits are unverified. |
| 126 | 12/03 19:47 | 4 | 1 | High | D | U.S. | Watch | Next check | Chemical claims carry. Saudi naval deaths have competing explanations. |
| 127 | 12/04 07:49 | 4 | 1 | High | R | World | Watch | Next check | Sarov blast reported conventional. Resurfaced CENTCOM item dates to May. |
| 128 | 12/04 11:52 | 4 | 1 | Low | R | Indiana | Note fuel price | Before tax resumes | Tax holiday ends. Higher pump prices warrant a budget note. |
| 129 | 12/04 15:53 | 4 | 1 | High | R | U.S. | Watch | Next check | Jail hoax alerts were disclosed Dec 4. Evidence points to mid-November. |
| 130 | 12/04 19:48 | 4 | 1 | High | R | Indiana | Check site if affected | Site only | Crawfordsville mall evacuation is local. Fort Wayne power largely restored. |
| 131 | 12/05 07:54 | 4 | 2 | Mod | R | Fuel link | Check fuel | Within 72 h | Several reported Fujairah-area hits affect a route beyond Hormuz. |
| 132 | 12/05 11:49 | 4 | 2 | Mod | R/D | Fuel link | Check fuel | Same window | Named tanker hit carries. F-16 cause has competing accounts. |
| 133 | 12/05 15:47 | 4 | 2 | Mod | R | U.S. | Review defenses if responsible | Within 24 h | Log cites a new FBI PSA. Gulf fuel watch carries. Five tanker blasts remain unverified. |

## 3. Results

### Agreement and disruption

**Established —** This cross-tab compares digits under the stated replay. Every disagreement and its reason is in the numbered table. Dropping the duplicate gives **1 match in 132 distinct entries**. Both series change digits **nine times** between consecutive entries. This measures level changes, with phone delivery and household action unverified.

| Live level | V5 1 | V5 2 | Total |
|---|---:|---:|---:|
| 1 | 1 | 0 | 1 |
| 2 | 3 | 0 | 3 |
| 3 | 22 | 15 | 37 |
| 4 | 39 | 51 | 90 |
| 5 | 0 | 2 | 2 |
| **Total** | **65** | **68** | **133** |

**Established —** There were **two live episodes at 4 or higher**. Nov 11 lasted **4 h 7 min** by the log. The second starts Nov 13 at 11:57 and is still open at the last check, **22 d 3 h 50 min** later. The two Peoria 5s occupy **7 h 53 min** by the log. These are elapsed times between recorded levels, with changes between checks unobserved.

**Hypothesis —** Under v5’s action meanings, none of the 92 old 4/5 readings supplied a Fort Wayne reason to put ordinary plans aside or take immediate protective action. The strongest evidence of overreach is Peoria’s one-mile boundary, which was already known at the first 5. The later all-clear strengthens that finding. Live 4 called for packing and checking in, closer to v5 **READY** than v5 **PRIORITY SHIFT**. The history does not measure actual trips, work interruptions or spending.

### Lead time and missed alerts

| Moment | Lead time and interpretation |
|---|---|
| First PREPARE | **Established —** Live first reached 2 on Nov 3 at 13:15. The replay first reaches 2 on Nov 9 at 12:06, **5 d 22 h 51 min later**. **Hypothesis —** That delay filters out target lists, the habitual shipping pattern, and the tax order. The first replay 2 comes **1 d 19 h 44 min before** the Bessent check, on a separate fuel issue. |
| First READY-like action | **Established —** Live first reached numeric 3 on Nov 3 at 13:20. It first called for packed supplies and vehicles at 4 on Nov 11 at 07:50. **Hypothesis —** V5 never reaches READY, so there is no finite READY lead time. It flags the Bessent protective move for limited preparation at the same logged check. |
| FAA ground stop | **Established —** The Nov 13 evening entry gives a start near 15:54 and first records it at 19:52, a **3 h 58 min** gap. Live was already 4. **Hypothesis —** V5 gives travelers a flight check at first observation. The replay provides no advance warning before the stop. |
| Peoria | **Established —** The order began Nov 13 at 20:02 ET. The first logged 5 was Nov 14 at 07:57, **11 h 55 min later**. **Reported —** Satya’s transcript places the first wire item at 02:28, **5 h 29 min before** the check. **Hypothesis —** Both scales would benefit from processing verified location-specific orders as they arrive. [Nov 14 wire transcript](<C:/Users/lilli/AI-Shared/transcripts/satya-twin/2026-11-14.md>) |
| Late-November service failures | **Established —** The first Rochester entry says the outage had lasted nearly a week and was already restored. The Dec 2 entry likewise looks back on a restored Dec 1 Indy outage. A Fort Wayne outage was still current in the Nov 23 afternoon check. **Hypothesis —** Earlier utility or public-safety feeds could have prompted backup contact checks. The replay can flag the Fort Wayne outage when logged. It cannot backdate an alert to the start of the other two. |
| Dec 4–5 fuel tax | **Established —** The Dec 4 07:49 entry records that the holiday ends that night. **Hypothesis —** A separate price reminder had roughly **16 hours** of potential value for anyone already planning to buy gas. V5 stays at AWARE on the price change because the check shows no shortage. |
| Dec 5 FBI warning | **Reported —** The 15:47 log entry cites an FBI advisory and describes attacks dating back to October. **Hypothesis —** The warning calls for a same-check defensive review by responsible operators. The record supplies no basis for a READY alert to Fort Wayne households. |

**Established —** The record gives no documented Fort Wayne injury, missed protective order or lost last-safe-action window against which to score a household false negative. **Hypothesis —** The local outage examples expose a collection gap. A lower household number is only defensible if time-sensitive local problems can still reach the people affected.

### Negative controls and de-escalation

- **Established — Nov 11.** The 07:50 live 4 follows a recorded protective move. Jaron’s lowering decision is cited at 08:27, **37 min** later. The log first records 3 at 11:57. **Hypothesis —** The relocation supports a contact check. It does not establish an operational plot in Indiana. An indictment closes or narrows the cases it covers. Other allegations still need their own evidence.
- **Established — Nov 14.** Peoria’s order was lifted at 14:00 ET. The next entry at 15:50 records the all-clear, **1 h 50 min** later. **Hypothesis —** V5 drops Fort Wayne from 2 to 1 at that entry. An open investigation does not keep the evacuation active.
- **Established — Nov 25 Iowa.** The log describes a real evacuation and a wider shelter instruction for planned Army disposal. The live check explicitly declines the literal Midwest 5. **Hypothesis —** The affected Iowa locations follow their own orders. The two different protective actions are a good test of the v5 action field.
- **Established — Nov 16/21 Illinois dam.** The Nov 21 entry puts the reported attempt on Nov 16 and says it was blocked. The dam remained operational. **Hypothesis —** Give operators an investigation note. The blocked attempt adds no household escalation.
- **Established — Nov 13 FAA and Nov 19 payment vendors.** The ground stop disrupted flights, and subsequent checks cite router flooding with the final cause still pending at that point. The vendor breach exposed marketing data and the log says payment systems were unaffected. **Hypothesis —** A flight disruption and a data breach call for different actions. Neither establishes a payment or transport attack campaign.
- **Established — Dec 4 Crawfordsville.** The history reports a gas/CO evacuation at a mall. **Hypothesis —** A current instruction applies to people at the site. The word “evacuated” alone supplies no Fort Wayne travel instruction.

| Story counted once | Event date, report date and effect on the level |
|---|---|
| Nov 3 chemical warning | **Disputed —** The NYT reported the warning on Nov 3. Repeats supplied no independent confirmation of a chemical operation. **Established —** Live first explicitly ages it out Nov 14 at 19:56, **11 d 1 h 26 min** after its first logged use. **Hypothesis —** It contributes no v5 preparation from the first check. |
| Summer water incidents | **Reported —** The main incident is dated July 26–28, with the account covering summer activity. The WSJ item is dated Nov 12 and enters the live log Nov 13 at 11:57. **Established —** It was dropped as a new trigger Nov 14 at 19:56, **31 h 59 min** later. **Hypothesis —** It belongs in the continuing water-security background from its first appearance. |
| Oman navigation site and Bahrain radar | **Established —** Oman’s denial of the Didamar hit appears in the Nov 14 19:56 audit, about **3 d 4 h** after the Nov 11 first logged report. CENTCOM disputed Bahrain radar damage **4 h 5 min** after the claim first appeared on Nov 13. **Hypothesis —** Update each disputed detail immediately. Retain the separately confirmed Bahrain drone interception. |
| DC plot reporting | **Disputed —** CNN’s Nov 16 report first enters the replay Nov 17. Later stories dispute credibility and sourcing, and several echo earlier briefings. **Hypothesis —** Track the Israel Hayom drone story and CNN chemical/radiological story as related reports with uncertain overlap. A repeated relocation is one defensive action. Neither plot story restarts a Fort Wayne escalation clock. |
| Cloud One and jail vendor | **Reported —** Cloud One was reported Nov 27, then described Nov 29 as an earlier-2026 event. The jail breach was reported Dec 4 with a Nov 16 attacker email cited as a date clue. **Hypothesis —** Both belong in an operator’s incident review. Household escalation would need evidence of an active, relevant loss of service. |
| Federal breach cluster and outage count | **Established —** The log discusses USDA, FBI NCIC, CIA/ODNI and FinCEN as four affected systems, with mixed event, discovery and disclosure dates. It later reports an attribution for some of them. **Hypothesis —** Count the affected systems and track actor attribution independently. Shared tooling and close dates do not establish one campaign. The running “9+5” outage tally has no matched normal baseline in the record. |

**Hypothesis —** Store one record per incident with event time or date range, discovery time, report time, origin of the evidence, affected area, current impact and next review. A republication inherits its original evidence. A correction, all-clear or downgrade in evidence takes effect on the next decision. An active service impact may continue to count when refreshed by a new status check. Use comparable historical windows, outage sizes and durations before scoring unusual frequency.

### Geography

**Established —** Live 1 was driven by overseas tension. All three live 2s cited overseas developments alongside the Indiana fuel-cost order. Of the 37 live 3s, **29** occur before the Nov 11 Bessent escalation and are driven chiefly by foreign events or claims. The other **eight** follow that escalation and mix foreign boxes with the domestic threat context. Both live 5s come from one out-of-state order. None of the live 4s records a Fort Wayne protective order or failure of a regional essential service as the reason for the 4.

**Hypothesis —** The table below assigns one main geography per replay rating. Where the row has several inputs, it uses the one driving the listed action or watch. The fuel-link column means a possible supply channel from abroad. No Indiana supply interruption is assumed.

| V5 | Overseas background | Overseas fuel link | National or other U.S. | Regional, outside Indiana | Fort Wayne or Indiana |
|---|---:|---:|---:|---:|---:|
| 1 AWARE | 27 | 1 | 32 | 2 | 3 |
| 2 PREPARE | 0 | 15 | 47 | 4 | 2 |

**Hypothesis —** The **15 of 68** overseas fuel-linked PREPAREs are the most sensitive to interpretation. Requiring measured Indiana supply deterioration would recode those to AWARE under this table’s primary-driver rule. It would postpone the first PREPARE to Nov 11 at 07:50. That is a useful decision to make explicitly before adopting v5.

## 4. Gaps and proposed thresholds

**Hypothesis —** V5 needs a defined audience, rules for independent evidence, a clock, and a geographic boundary for each action. Use **home** for the household’s location and ordinary routes, with roughly 50 miles as a screening radius. Use **connected region** for a verified dependency on the affected service or route. A 250-mile search radius can help find reports. An alert’s actual boundary comes from the order, service area, travel route or measured failure.

| Move | Proposed threshold |
|---|---|
| **1 → 2 PREPARE** | **Hypothesis —** Name a low-cost action useful to the affected household, traveler or service user. Require a current service problem, a new incident with a specific route or supply link, or a specific warning backed by a documented operational precaution. Review within 24 hours. For a foreign supply incident, cap the initial check at 72 hours from the event or first usable observation. |
| **2 → 3 READY** | **Hypothesis —** Require a verifiable warning for the household’s location or route that calls for completed preparation within 72 hours, **or** a confirmed essential-service loss in the household’s area or documented service chain with no restoration estimate or an estimate beyond 24 hours. The loss must affect an action the household can take. For inferred impact, require an accountable primary source plus a separate operational observation. An original official instruction establishes its own scope and validity. |
| **3 → 4 PRIORITY SHIFT** | **Hypothesis —** Require a serious household consequence and a last safe start within **24 hours**. Calculate it from expected onset or route closure, the time the protective task takes, and a stated travel or setup margin. Require either an official pre-action warning for that location or two independent, time-stamped observations that establish the affected service or route and the shrinking window. Name the plan to postpone and the action that takes its place. |
| **4 → 5 ACT** | **Hypothesis —** Trigger immediately on a current, authenticated protective order covering the person’s location or on directly observed immediate danger to that person. The number may skip. An evacuation sends people out of the stated area using official route guidance. A shelter order keeps them sheltered as directed. Record the hazard, area, instruction, issue time and expiry or all-clear source. One valid issuing authority is sufficient. |
| **Down or expire** | **Hypothesis —** Drop an action when the order lifts, the action window passes, or the required evidence fails. Refresh an inferred 4 within **four hours** or sooner when its window closes. Review 3 at every check. Give unverified claims a review within **24 hours** and keep them at AWARE until relevant evidence changes. Use elapsed event age and current impact to decide whether old evidence still counts. |

## 5. Stale checks and signal security

### Stale checks

- **Established —** There are **33 gaps longer than six hours** between entries. Thirty-one are about 12 hours. The others are **20 h 1 min** and **47 h 16 min**. The inspected sender buzzes on a numeric change. The page prints timestamps and has no active stale check. The NTAS command does not record a fresh full reading when it leaves the level unchanged. [Sender and NTAS check](<C:/Users/lilli/AI-Shared/tools/safety_signal.py:68>) · [Page generator](<C:/Users/lilli/AI-Shared/tools/signal_page.py:48>)
- **Hypothesis —** **Yes, notify Jaron separately.** Give each scheduled full check a due time. A successful check should send an authenticated heartbeat even if the level is unchanged. An independent watcher should show **STALE** and send one notice **30 minutes past a missed due time**, with one recovery notice after the next successful check. Show the last good level and time beside STALE. Label source failures and phone-delivery failures separately.
- **Hypothesis —** If coverage is promised around the clock, schedule the overnight checks and use **six hours since the last good reading** as an outer stale limit. Under the logged daytime cadence, show the next expected check and judge routine lateness against that schedule. Peoria shows the value of an independent route for urgent, verified local orders between full checks.
- **Established —** The separate MSI watcher’s checked-in code has an authenticated heartbeat endpoint and a five-minute polling design. Its existence does not establish that Satya’s checks completed or that a safety buzz was received. [MSI watcher](<C:/Users/lilli/AI-Shared/projects/msi-watch/README.md>) · [Worker code](<C:/Users/lilli/AI-Shared/projects/msi-watch/worker/src/index.js>)

### Authentication, separation and recovery

| Question | Finding and proposed change |
|---|---|
| **Are safety messages authenticated?** | **Established —** The Python sender posts to an HTTPS topic URL. Its request shows no `Authorization` header or message signature. `SIGNAL_BY` supplies a display name. Server access controls and phone verification were unverified. **Hypothesis —** Give the safety topic a dedicated publisher identity and separate subscriber access. Sign the level, hazard, location, action, issue time, expiry and sequence number. Verify the signature and freshness on the receiving side before treating the message as an instruction. [Phone sender](<C:/Users/lilli/AI-Shared/tools/safety_signal.py:58>) · [CLI identity](<C:/Users/lilli/AI-Shared/tools/safety_signal.py:100>) |
| **Are readers separated from actors?** | **Established —** Wire notes describe the wire as flagging headlines and Satya as deciding the level. The live CLI accepts a caller’s level and free text, then writes state and can buzz the phone. The inspected path shows no enforced boundary between a news-reading agent with CLI access and the sender. Actual account permissions were unverified. **Hypothesis —** Give readers only a write-only evidence queue. A separate service checks structured fields and approved authority evidence, applies the thresholds, and publishes. Treat all outside text as data. A headline or inbox item should have no path to a command or publish credential. [Wire transcript](<C:/Users/lilli/AI-Shared/transcripts/satya-twin/2026-11-14.md>) · [Level setter](<C:/Users/lilli/AI-Shared/tools/safety_signal.py:68>) |
| **Least privilege and reliability** | **Established —** The sender reads its topic from a shared secrets-file path shown in code. The setter writes state and history before attempting delivery. A send failure after those writes can leave a later same-level check with no resend. A missing or unreadable state file defaults to level 0. The NTAS path counts XML alert tags and can raise to 4 without checking geography in that code. **Hypothesis —** Use separate reader, decision and publisher identities. Give the publisher one topic credential. Validate level, scope and timing before writing. Record delivery separately and retry pending messages with the same ID. Show unreadable state as unavailable. Parse and validate official alert scope, status and expiry. [State load and publication order](<C:/Users/lilli/AI-Shared/tools/safety_signal.py:51>) · [NTAS check](<C:/Users/lilli/AI-Shared/tools/safety_signal.py:89>) |
| **Internet or MSI loss** | **Hypothesis —** Keep the missed-check timer off the MSI. Give the phone a locally cached last-good reading and expiry so it can show stale even when delivery is down. Keep a printed card and offline phone copy with meeting points, contacts, who picks up whom, and shelter and evacuation instructions. Keep a battery radio and a second household contact method. During a communications loss, use local official warnings and observed conditions. Silence alone does not call for moving. On recovery, check fresh sources before issuing an action and suppress expired messages. |

**Established —** Verification was local and read-only. I checked the 133 entries, the duplicate, the timing arithmetic, the script, and the related local code and transcript excerpts. Live phone delivery, topic permissions, the outside incident sources and the exact FBI advisory wording remain unverified. No files were changed or messages sent.

**Next thing — Hypothesis:** Put the proposed thresholds through a shadow replay. Start with the same Peoria order against one address inside its one-mile boundary and one in Fort Wayne.