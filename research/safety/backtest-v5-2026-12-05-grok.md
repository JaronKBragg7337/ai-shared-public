I'll backtest the proposed scale against the live history in time order, using only what each check knew at the time. First I'll read the proposed scale, the live rules, and the check log.

The live log is too large to read in one pass. I'll pull the check structure and the scale notes first, then walk the 133 checks in order.

The log mixes one-line checks with later multi-line writeups. I'll parse every timestamped check into a compact record before scoring.

The level stays at 4 for three weeks after Peoria. I'll pull the facts that actually changed, then score each check from only what was known at the time.

The proposed scale, scored with the thresholds in section 4, matches the live number on 4 of 133 checks. It never reaches 3 READY, 4 PRIORITY SHIFT, or 5 ACT. The live log spends about 528 hours at 4 and 8 hours at 5. The digits do not mean the same action: live 4 means pack and confirm the meeting point, and proposed 4 means postpone work. Proposed PREPARE starts at the same check as live level 2, Nov 3 at 1:15 PM, when US-Iran fire is first confirmed. Nothing in these checks is an Allen County order, a local outage, or a confirmed imminent attack on this household. Peoria was a real bomb and a real 1-mile evacuation about 230 miles away. Live went to 5. The proposed scale stays at 2, then drops when the order lifts. The long live 4 is held by claims the log calls unconfirmed, by old events, and by "not debunked." Safety buzzes are not signed. The news reader is the seat that sets the level. A stopped checker sends nothing. The FBI PSA of Dec 5 is real. It matches check 133. It tells organizations to harden systems. It is not an order to leave.

Nothing in the folder was changed. Nothing was sent. No key file was opened. Each new level below is a hypothesis under section 4. Each old level is established from `state/safety-signal.md`. Facts named in the notes are what that check recorded.

## 1. How to read the table

Tracks are threat severity, evidence, geography, action, and time window.

Severity: `words`, `base` (same war, same zone), `new`, `step` (confirmed damage or a costly official act), `cyber`, `local`. Evidence: `est` established, `rep` reported, `disp` disputed. Geography: `far`, `nation`, `region`, `home`. Action: `watch`, `check`, `ready`, `shift`, `act`. Window: `none`, `days`, `hours`, `now`.

Check 1 uses the old 0–3 scale. From check 2 on, the live scale is the 0–5 checklist in `tools/safety_signal.py`. Checks 100 and 101 are the same Nov 27, 3:50 PM text written twice. The story is counted once. Both rows stay, because the file has 133 headers.

| # | When (ET) | Old | New | Tracks | Note |
|---|---|---|---|---|---|
| 1 | 11-01 01:59 PM | 1 | 1 | words/rep/far/watch/none | Readiness order and a target list. No launch. |
| 2 | 11-03 01:15 PM | 2 | 2 | new/rep/far/check/days | First confirmed US-Iran fire. Price order is not a shortage. |
| 3 | 11-03 01:20 PM | 3 | 2 | new/rep/far/check/days | Tanker hits called borderline. Round-up does not add a level. |
| 4 | 11-03 01:55 PM | 2 | 2 | new/rep/far/check/days | Baseline rule added. Same fire, still inside 72 hours. |
| 5 | 11-03 04:01 PM | 2 | 2 | new/rep/far/check/days | Same. Log now calls the Indiana order a gas-tax pause. |
| 6 | 11-03 06:30 PM | 3 | 2 | new/rep/far/check/days | NYT chemical claim is disputed. It does not raise the number. |
| 7 | 11-03 08:11 PM | 3 | 2 | new/rep/far/check/days | Still disputed. No Israeli chemical guidance. |
| 8 | 11-04 08:04 AM | 3 | 2 | new/rep/far/check/days | Mine claims unverified. Chemical claim unchanged. |
| 9 | 11-04 12:02 PM | 3 | 2 | new/rep/far/check/days | Israeli official says no chemical capability against Israel. Not treated as proof. |
| 10 | 11-04 04:04 PM | 3 | 2 | new/rep/far/check/days | Strike talk is words. No new landed fact. |
| 11 | 11-04 08:06 PM | 3 | 2 | new/rep/far/check/days | Large-strike window passed with no campaign. |
| 12 | 11-05 08:12 AM | 3 | 2 | new/rep/far/check/days | Same disputed claim. Indiana outages called normal. |
| 13 | 11-05 12:10 PM | 3 | 2 | new/rep/far/check/days | Personnel pull is one report, already inside the fire window. |
| 14 | 11-05 04:04 PM | 3 | 2 | new/rep/far/check/days | Jerusalem school event ruled an accident. |
| 15 | 11-05 08:14 PM | 3 | 2 | new/rep/far/check/days | Houthi airport claim has no Saudi confirmation. |
| 16 | 11-06 08:19 AM | 3 | 2 | new/rep/far/check/days | Still inside 72 hours of the first fire. |
| 17 | 11-06 12:23 PM | 3 | 2 | new/rep/far/check/days | Last check of that 72-hour window. |
| 18 | 11-06 04:09 PM | 3 | 1 | base/disp/far/watch/none | Fire is now baseline. Chemical claim still disputed. |
| 19 | 11-06 08:07 PM | 3 | 1 | base/disp/far/watch/none | Same. |
| 20 | 11-07 04:08 PM | 3 | 1 | base/disp/far/watch/none | Missile-range talk is words. |
| 21 | 11-07 08:11 PM | 3 | 1 | base/disp/far/watch/none | Houthi land claims. Saudi has not confirmed damage. |
| 22 | 11-08 08:10 AM | 3 | 2 | step/est/far/check/days | Saudi ministry confirms Aramco Tower damage. Debris, no casualties. |
| 23 | 11-08 12:05 PM | 3 | 2 | step/est/far/check/days | Same confirmation. |
| 24 | 11-08 04:06 PM | 3 | 2 | step/est/far/check/days | Same. |
| 25 | 11-08 08:03 PM | 3 | 2 | step/est/far/check/days | Same. |
| 26 | 11-09 08:05 AM | 3 | 2 | step/est/far/check/days | Same window. |
| 27 | 11-09 12:06 PM | 3 | 2 | step/est/far/check/days | Pipeline fire reported. Ops later called unaffected. Does not extend the window. |
| 28 | 11-09 04:06 PM | 3 | 2 | step/est/far/check/days | Same window. |
| 29 | 11-09 08:04 PM | 3 | 2 | step/est/far/check/days | Limited pipeline fire. Operations unaffected. |
| 30 | 11-10 07:54 AM | 3 | 2 | step/est/far/check/days | France fridge sabotage is an October event. Capped. |
| 31 | 11-10 11:55 AM | 3 | 2 | step/est/far/check/days | Tankers moved off RAF Mildenhall. Starts its own 72 hours. |
| 32 | 11-10 03:55 PM | 3 | 2 | step/est/far/check/days | Same. |
| 33 | 11-10 07:56 PM | 3 | 2 | step/est/far/check/days | Same. |
| 34 | 11-11 07:50 AM | 4 | 2 | step/est/far/check/days | Treasury confirms Bessent moved to a base. Still a kit check here. |
| 35 | 11-11 11:57 AM | 3 | 2 | step/rep/far/check/days | Jaron lowered the live 4. Proposed level was already 2. |
| 36 | 11-11 03:54 PM | 3 | 2 | step/rep/far/check/days | Didamar navigation attack reported. Not yet denied. |
| 37 | 11-11 07:48 PM | 3 | 2 | step/rep/far/check/days | Short trigger set through Nov 25. Proposed scale has no short trigger. |
| 38 | 11-12 07:51 AM | 3 | 2 | step/rep/far/check/days | Mildenhall window still open. |
| 39 | 11-12 11:53 AM | 3 | 2 | step/rep/far/check/days | Same. |
| 40 | 11-12 03:54 PM | 3 | 2 | step/rep/far/check/days | New Houthi claims. Saudi has not confirmed damage. |
| 41 | 11-12 07:55 PM | 3 | 2 | step/rep/far/check/days | Saudi reports intercepts. No confirmed damage. |
| 42 | 11-13 07:52 AM | 3 | 2 | step/rep/far/check/days | Bahrain radar claim not verified. Last Mildenhall check. |
| 43 | 11-13 11:57 AM | 4 | 2 | step/est/nation/check/days | Water-cyber story is a July event. Bessent move still inside 72 hours. |
| 44 | 11-13 03:56 PM | 4 | 2 | step/est/nation/check/days | CENTCOM: Bahrain drones downed, no damage. July incidents stay old. |
| 45 | 11-13 07:52 PM | 4 | 2 | step/est/nation/check/days | Nationwide ground stop, cause unknown. Kit check for this evening. Flights are the affected function. |
| 46 | 11-14 07:57 AM | 5 | 2 | local/est/region/check/hours | Peoria 1-mile order still up. Bomb rendered safe. Site not cleared. No Indiana order. |
| 47 | 11-14 11:47 AM | 5 | 2 | local/est/region/check/hours | Search still live. About 230 miles from Fort Wayne. |
| 48 | 11-14 03:50 PM | 4 | 2 | step/rep/far/check/days | Order lifted. No second device. Didamar not yet denied. |
| 49 | 11-14 07:56 PM | 4 | 1 | words/disp/far/watch/none | Oman denies Didamar. Chemical claim aged out in the log. Israel Hayom plot is one paper. |
| 50 | 11-15 07:53 AM | 4 | 1 | words/disp/far/watch/none | Plot still unconfirmed by CIA, White House, or Secret Service. |
| 51 | 11-15 11:48 AM | 4 | 1 | words/disp/far/watch/none | FBI confirms the Peoria device. No suspect. Closed as a local order. |
| 52 | 11-15 03:55 PM | 4 | 1 | words/disp/far/watch/none | Relocation of officials is days old. Plot still single-thread. |
| 53 | 11-15 07:48 PM | 4 | 1 | words/disp/far/watch/none | DHS calls the threats aspirational. |
| 54 | 11-16 07:53 AM | 4 | 1 | words/disp/far/watch/none | Same. |
| 55 | 11-16 11:54 AM | 4 | 1 | words/disp/far/watch/none | A person is questioned at the Peoria plant. No Iran link. |
| 56 | 11-16 03:54 PM | 4 | 1 | words/disp/far/watch/none | Mayor says a suspect is in custody. |
| 57 | 11-16 07:50 PM | 4 | 1 | words/disp/far/watch/none | Iran denies the plot story. A denial is not the reason for the low number. The evidence never cleared. |
| 58 | 11-17 07:57 AM | 4 | 1 | words/disp/far/watch/none | CNN: dirty-bomb options against officials in DC. Not imminent. White House: no credible threat. |
| 59 | 11-17 11:48 AM | 4 | 1 | words/disp/far/watch/none | Same story. Officials split. |
| 60 | 11-17 03:56 PM | 4 | 1 | words/disp/far/watch/none | Bahrain drones intercepted. Same Gulf pattern. |
| 61 | 11-17 07:59 PM | 4 | 1 | words/disp/far/watch/none | Kuwait reports intercepts. No damage named. |
| 62 | 11-18 07:49 AM | 4 | 1 | words/disp/far/watch/none | Kuwait says Patriot drones were intercepted. No casualties. |
| 63 | 11-18 11:54 AM | 4 | 1 | words/disp/far/watch/none | Hearing: plotting "increased," and also "aspirational." |
| 64 | 11-18 03:53 PM | 4 | 1 | words/disp/far/watch/none | Same. |
| 65 | 11-18 07:57 PM | 4 | 1 | words/disp/far/watch/none | Rubio: no imminent threat. That is timing. The claim stays disputed. |
| 66 | 11-19 07:56 AM | 4 | 1 | words/disp/far/watch/none | Trump says Iran is "looking at gases." No public evidence in the check. |
| 67 | 11-19 11:55 AM | 4 | 1 | words/disp/far/watch/none | Same claim, more outlets. Counted once. |
| 68 | 11-19 03:53 PM | 4 | 1 | words/disp/far/watch/none | FBI: largely aspirational. |
| 69 | 11-19 07:49 PM | 4 | 1 | words/disp/far/watch/none | A payment-vendor breach is noted. No household function down. |
| 70 | 11-20 07:55 AM | 4 | 1 | words/disp/far/watch/none | Same disputed set. |
| 71 | 11-20 11:56 AM | 4 | 1 | cyber/rep/nation/watch/days | USDA farm systems offline. Not power, fuel, water, or phones here. |
| 72 | 11-20 03:55 PM | 4 | 1 | cyber/rep/nation/watch/days | Same cyber story. |
| 73 | 11-20 07:51 PM | 4 | 1 | cyber/rep/nation/watch/days | Same. |
| 74 | 11-21 07:50 AM | 4 | 1 | cyber/rep/nation/watch/days | NCIC probe added. Same story. |
| 75 | 11-21 11:49 AM | 4 | 1 | cyber/rep/nation/watch/days | Algonquin Dam attempt blocked. Dam kept running. Event was Nov 16. |
| 76 | 11-21 03:49 PM | 4 | 1 | cyber/rep/nation/watch/days | Aviation notice names no specific plot. |
| 77 | 11-21 07:49 PM | 4 | 1 | cyber/rep/nation/watch/days | Same. |
| 78 | 11-22 07:48 AM | 4 | 1 | cyber/rep/nation/watch/days | Same cyber story, past 72 hours. |
| 79 | 11-22 11:52 AM | 4 | 1 | cyber/rep/nation/watch/days | Bahrain attack is in the Gulf. The level stays on the disputed homeland claim. |
| 80 | 11-22 03:50 PM | 4 | 1 | cyber/rep/nation/watch/days | Rabigh hit is a claim. Saudi has not confirmed. |
| 81 | 11-22 07:55 PM | 4 | 1 | cyber/rep/nation/watch/days | Same. |
| 82 | 11-23 07:55 AM | 4 | 1 | cyber/rep/nation/watch/days | Nuclear-satellite claim is press. Kremlin denies it. Not a test. |
| 83 | 11-23 11:48 AM | 4 | 1 | cyber/rep/nation/watch/days | Same. |
| 84 | 11-23 03:51 PM | 4 | 1 | words/disp/far/watch/none | Cyber premium expired. No new class of event. |
| 85 | 11-23 07:53 PM | 4 | 1 | words/disp/far/watch/none | Tanker-router probe is a report. No Indiana failure. |
| 86 | 11-24 07:55 AM | 4 | 1 | words/disp/far/watch/none | Same disputed chemical claims. |
| 87 | 11-24 11:52 AM | 4 | 1 | words/disp/far/watch/none | Same. |
| 88 | 11-24 03:52 PM | 4 | 1 | words/disp/far/watch/none | CIA unclassified-system breach joins the same cyber story. |
| 89 | 11-24 07:48 PM | 4 | 1 | words/disp/far/watch/none | Same wave, disclosed late. |
| 90 | 11-25 07:48 AM | 4 | 1 | words/disp/far/watch/none | FinCEN is the same story. Ras Tanura is a claim. |
| 91 | 11-25 11:50 AM | 4 | 1 | words/disp/far/watch/none | Same. |
| 92 | 11-25 03:48 PM | 4 | 1 | words/disp/far/watch/none | Katz sleeper-cell claim. US had not verified it. |
| 93 | 11-25 07:52 PM | 4 | 1 | words/disp/far/watch/none | Short-trigger end date arrives. The live 4 does not drop. |
| 94 | 11-26 07:49 AM | 4 | 1 | words/disp/far/watch/none | Log says the short trigger was kept with no end date. |
| 95 | 11-26 11:51 AM | 4 | 2 | step/est/far/check/days | Kuwait strike killed two technicians. New casualty fact. Far. |
| 96 | 11-26 03:49 PM | 4 | 2 | step/est/far/check/days | Jazan refinery death, operations paused. Same 72 hours. |
| 97 | 11-26 07:55 PM | 4 | 2 | step/est/far/check/days | LaGuardia tip is unconfirmed. No ground stop. Does not raise further. |
| 98 | 11-27 07:57 AM | 4 | 2 | step/est/far/check/days | Cloud One is a reported military breach. Air Force not confirming. Does not add a level. |
| 99 | 11-27 11:54 AM | 4 | 2 | step/est/far/check/days | State-media video naming US firms is propaganda. No plot found. |
| 100 | 11-27 03:50 PM | 4 | 2 | step/est/far/check/days | Duplicate of the next line. |
| 101 | 11-27 03:50 PM | 4 | 2 | step/est/far/check/days | Same text as check 100. |
| 102 | 11-27 07:55 PM | 4 | 2 | step/est/far/check/days | Casualty window still open. |
| 103 | 11-28 07:48 AM | 4 | 2 | step/est/far/check/days | Same. |
| 104 | 11-28 11:52 AM | 4 | 2 | step/est/far/check/days | Same. |
| 105 | 11-28 03:54 PM | 4 | 2 | step/est/far/check/days | No new box in the check. |
| 106 | 11-28 07:51 PM | 4 | 2 | step/est/far/check/days | College Board hack is student-aid access. Same cyber family. |
| 107 | 11-29 07:57 AM | 4 | 2 | step/est/far/check/days | Last morning of the casualty window. |
| 108 | 11-29 11:50 AM | 4 | 2 | step/est/far/check/days | Window ends. Ghawar flaring is not yet a hard confirmation. |
| 109 | 11-29 03:50 PM | 4 | 1 | base/disp/far/watch/none | Back to watch. Claims continue. No new established class. |
| 110 | 11-29 07:47 PM | 4 | 1 | base/disp/far/watch/none | More Houthi claims. Saudi reports intercepts. |
| 111 | 11-30 07:50 AM | 4 | 1 | base/disp/far/watch/none | Chemical claim still disputed. Trump questions the urgency. |
| 112 | 11-30 11:52 AM | 4 | 1 | base/disp/far/watch/none | Named economic targets are words, if the war restarts. |
| 113 | 11-30 03:56 PM | 4 | 1 | base/disp/far/watch/none | Indiana outages called normal. No NTAS item. |
| 114 | 11-30 07:50 PM | 4 | 1 | base/disp/far/watch/none | Hormuz fire is baseline. |
| 115 | 12-01 07:48 AM | 4 | 1 | base/disp/far/watch/none | Same disputed claims. |
| 116 | 12-01 11:55 AM | 4 | 1 | base/disp/far/watch/none | Threats against ships and pipelines are words. |
| 117 | 12-01 03:55 PM | 4 | 1 | base/disp/far/watch/none | Tanker-mine claim called false by a US official in the check. |
| 118 | 12-01 07:49 PM | 4 | 1 | base/disp/far/watch/none | Same. |
| 119 | 12-02 07:52 AM | 4 | 1 | base/disp/far/watch/none | Cyber campaign continues. No household function down. |
| 120 | 12-02 11:53 AM | 4 | 1 | base/disp/far/watch/none | Embassy alerts are for US posts in the Gulf. |
| 121 | 12-02 03:56 PM | 4 | 2 | step/rep/far/check/days | Imagery shows damage at Uthmaniyah. Saudi has not confirmed. |
| 122 | 12-02 07:48 PM | 4 | 2 | step/rep/far/check/days | Same imagery window. |
| 123 | 12-03 07:49 AM | 4 | 2 | step/rep/far/check/days | Pentagon personnel breach joins the old cyber story. |
| 124 | 12-03 11:51 AM | 4 | 2 | step/rep/far/check/days | New chemical-warhead claim. Disputed. Does not raise further. |
| 125 | 12-03 03:47 PM | 4 | 2 | step/rep/far/check/days | More unverified Houthi claims. |
| 126 | 12-03 07:47 PM | 4 | 2 | step/rep/far/check/days | Same. |
| 127 | 12-04 07:49 AM | 4 | 2 | step/rep/far/check/days | Assessments in the check say Iran cannot launch one yet. |
| 128 | 12-04 11:52 AM | 4 | 2 | step/rep/far/check/days | Same window. |
| 129 | 12-04 03:53 PM | 4 | 2 | step/rep/far/check/days | Jail-tablet bomb threats are a mid-November event. Called hoaxes. No evacuation. |
| 130 | 12-04 07:48 PM | 4 | 2 | step/rep/far/check/days | Same. |
| 131 | 12-05 07:54 AM | 4 | 2 | step/rep/far/check/days | F-16 down, pilot rescued. Cause under investigation. Missile claim disputed. |
| 132 | 12-05 11:49 AM | 4 | 2 | step/rep/far/check/days | Nuclear-doctrine talk is words. The check says the doctrine is unchanged. |
| 133 | 12-05 03:47 PM | 4 | 2 | step/rep/far/check/days | FBI PSA is real and official. It is advice to organizations. It is not a local order. |

## 2. Agreement

**Established.** The numbers match on checks 1, 2, 4, and 5. That is 4 of 133, about 3 percent. The other 129 differ. 33 differ by one step, 36 by two steps, and 60 by three steps.

**Established from the two texts.** A live 3 means a full tank, some cash, and a test message. A live 4 means supplies packed, vehicles ready, and everyone checked in. A live 5 means run the transportation plan now. A proposed 2 means check supplies, fuel, communication, and transportation. A proposed 3 means finish practical prep and keep normal life. A proposed 4 means it can be reasonable to postpone work or a money commitment. A proposed 5 means do the act that fits the hazard.

**Hypothesis.** On that action reading, the live 4 is the proposed 3, and the live 2 is the proposed 2. The proposed scale still never enters the packed-car band. The disagreement is not a relabeling. The proposed scale stays in "live normally, and sometimes check the kit."

Where they differ, by range:

- Check 3. Live 3, proposed 2. The checker was unsure and took the higher box. The tanker hits are far.
- Checks 6–17. Live 3, proposed 2. The extra live point is the disputed Nov 3 chemical report.
- Checks 18–21. Live 3, proposed 1. The opening fire is older than 72 hours. Land claims are not confirmed.
- Checks 22–33. Live 3, proposed 2. Confirmed tower damage earns a kit check. It does not earn the live "widening" action for a household in Fort Wayne.
- Check 34. Live 4, proposed 2. A confirmed move of one cabinet official in Washington.
- Checks 35–42. Live 3, proposed 2. Jaron had already pulled the live 4 back.
- Checks 43–45. Live 4, proposed 2. A July water story, plus the Bessent move still inside 72 hours. The ground stop is only the evening check.
- Checks 46–47. Live 5, proposed 2. Peoria. No Indiana order.
- Check 48. Live 4, proposed 2. Order lifted. A far report is still inside its window.
- Checks 49–94 and 109–120. Live 4, proposed 1. Disputed plots, old or blocked cyber items, propaganda, and baseline war.
- Checks 95–108 and 121–133. Live 4, proposed 2. A confirmed far casualty, then later unconfirmed imagery of a gas plant.

## 3. Lead time

Hours are from each check until the next one. The last check has no following interval. **Established** from the timestamps.

| | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Live hours | 0 | 47 | 5 | 230 | 528 | 8 |
| Proposed hours | 0 | 439 | 379 | 0 | 0 | 0 |

**Established.** Both scales reach their cheap-prep number at check 2, Nov 3, 1:15 PM. The live scale reaches 3 thirty-five minutes later, reaches 4 on Nov 11 at 7:50 AM, and reaches 5 on Nov 14 at 7:57 AM. The proposed scale never reaches 3, 4, or 5.

**Hypothesis.** That is not a late warning. The proposed PREPARE point lands on the check that first confirms a new class of event: the opening fire, the confirmed tower damage, the Mildenhall move, the Bessent move, the open Peoria search, the Kuwait deaths, and the Ghawar imagery. It does not arrive earlier than the live scale before any of these. The live scale was already higher for other reasons.

**Established.** The shared lateness is the clock. Peoria's evacuation started at 7:02 PM CT on Nov 13, which is 8:02 PM ET. The first check to see it is Nov 14 at 7:57 AM ET. About 12 hours. No check runs overnight. A midnight check would have moved both scales earlier. The proposed result at that hour would have been 2.

## 4. Missed alerts

**Hypothesis.** I found no check where the proposed scale stayed at 1 through a confirmed new casualty, a confirmed costly official move, or an open regional evacuation. Those got a 2 on the check that reported them.

**Hypothesis.** Staying at 1 through the dirty-bomb reports would be a miss if those reports had been confirmed and imminent. The checks say the opposite: not imminent, officials split, White House saying there is no credible threat, and no later check through Dec 5 confirming use or a find. The claim stays on the page. It does not change the action.

**Established.** Indiana customer outages in the checks stay in the hundreds, on a base of about 3 million, and the log calls them normal. No check records an Allen County evacuation, a local shelter order, or a fuel shortage. The gas order is a tax pause.

**Hypothesis.** The USDA outage is the closest thing I kept at 1 that a narrower household might treat as a 2. It is farm-aid systems, not power, fuel, water, phones, or cards for this network. The scale should say whose payments count. That is a gap, below.

## 5. Unneeded disruption

The question asks for a 4 or a 5 that later checks showed was not warranted.

**Established.** The proposed scale issues no 4 and no 5. On that definition it causes no unneeded disruption.

**Established.** Live check 34 is a 4 for about 4 hours. Jaron lowered it at 8:27 AM. No later check shows an attack on this household.

**Established.** Live checks 46 and 47 are a 5 for about 8 hours. Check 48 lifts the Peoria order. No second device. No suspect that day. No public Iran link. Nothing ordered for Indiana.

**Established.** Live level 4 then runs from Nov 13 at 11:57 AM through Dec 5 at 3:47 PM, except those 8 hours at 5. Later checks still show no Indiana alert, no NTAS bulletin, and no national fuel shock. The log keeps saying prices are not a shock. **Hypothesis.** Three weeks of packed cars and confirmed meeting points was not matched by a hazard at this house.

The proposed 2s that later cooled are the Aramco office-tower damage, the Didamar report, and Peoria after the all-clear. **Hypothesis.** A kit check was still the proportionate act on the day. The definition of unneeded disruption here is a 4 or a 5.

## 6. Negative controls

**Peoria, Nov 14. Established.** A real bomb at an ethanol plant. A mandatory 1-mile evacuation. About 230 miles from Fort Wayne. The device was rendered safe the night before the first check. The order lifted at 1 PM CT on Nov 14. Live went 4, then 5, then 4. Proposed is 2, then 2, then 1 on the denial check that evening. Another city's leave-order is not an act-now for Fort Wayne. It is also not a shelter order here.

**Nov 11. Established.** Live hit 4 because Treasury confirmed that Secretary Bessent moved to a base, and because of an intelligence memo. Jaron called it a get-ready moment and set 3, with a short trigger back to 4 through Nov 25. Proposed is 2 before that check, 2 on it, and 2 after it. The short trigger is what later keeps old cyber headlines at 4. The proposed scale has no memory of that kind.

**Other controls. Established in the log, and the proposed level is the hypothesis.**

- The Nov 3 chemical report is disputed on the day it appears. Gulf officials call it unserious. Iran denies it. No chemical guidance is issued. An Israeli official says there is no capability against Israel. Live holds a 3 on it until the Nov 14 audit. Proposed never lets it move the number.
- The water-system story used on Nov 13 is a July 26–28 event. Live raises to 4. Proposed caps it at 1 because of the event date.
- The ground stop on Nov 13 evening is real and nationwide. The proposed 2 is for that evening. It does not stay up after the stop is over.
- The Indiana energy order is a gas-tax pause. The log says so by Nov 3 at 4:01 PM. It never adds a proposed level.
- The Algonquin Dam attempt was blocked. The dam kept running. The event was five days old when reported. Live counts it toward 4. Proposed stays at 1.
- The Mehr video is state media. The check says no plot was found. Live counts it as a named homeland threat. Proposed stays at 1.
- The LaGuardia report is an unconfirmed tip with no ground stop. Proposed stays at 1.
- The jail-tablet threats are hoaxes. The email is dated Nov 16 and reported Dec 4. Live counts them toward 4. Proposed does not.
- A quiet NTAS page is used in the log as "not evidence either way." Proposed does not treat silence as an all-clear, and does not treat it as a reason to stay high.
- The Russian satellite claim is a press report, denied by the Kremlin, with no test. Live counts it toward nuclear steps. Proposed stays at 1.
- Indiana outages, the closed United Fidelity Bank with deposits moved, and the Jerusalem school accident are all kept off the live 5, and off any proposed raise. Those are controls the live scale already passed.
- The log's own "possible links" and China-Taiwan notes are marked hypothesis and are not level inputs. Proposed leaves them there.

## 7. De-escalation

**Hypothesis, applied to established dates.**

- A disputed claim stops moving the number on the check it appears, unless a costly official act or a second hard source is already in hand. "Not debunked" is not a source.
- The same chemical and dirty-bomb story runs through the NYT, CNN, Katz, Trump's Fox remarks, and Soufan. It is one story. It is disputed from Nov 3 through Dec 5.
- USDA, NCIC, the CIA open-source system, FinCEN, Cloud One, College Board, and the later ARTEX items are one cyber campaign for level purposes. A new agency name does not refresh the clock.
- Houthi claims refresh the clock only when damage or a death is confirmed, or when imagery is offered as a hard look at a new site. Repeated claims do not.
- Hormuz mines and the Qeshm exchanges become baseline after 72 hours.
- Didamar is reported Nov 11 at 3:54 PM and denied by Oman on Nov 14 at 7:56 PM. The proposed level drops on the denial check. About 76 hours.
- Peoria drops on the all-clear check the same day. About 8 hours at the raised live number.
- The Bessent premium lasts 72 hours under the rule below, through the evening of Nov 13. The live short trigger is still being cited on Nov 26 with no end date.
- Event date is not report date. The France supermarket sabotage is Oct 11–12, reported Nov 9. The water incidents are July, reported Nov 12. The Handala email is Nov 16, reported Dec 4. Cloud One was "found within the past month." The FBI PSA covers attacks since at least October, and it points back to a Nov 13 FBI product. None of those clear a 3.
- Live de-escalation happens three times: 3 to 2 on Nov 3 when the baseline rule is added, 4 to 3 on Nov 11 when Jaron says so, and 5 to 4 when Peoria lifts. After Nov 14 the live number never falls below 4. **Established** from the transition list.

## 8. Geography

**Established as a classification of what set the live number.** Home means Fort Wayne or Allen County. Region means about 250 miles, including Peoria. Nation means the United States, outside this region. Far means the war abroad.

| Live level | Checks | What set it |
|---|---|---|
| 1 | 1 | Far. Words from Iran. |
| 2 | 3 | Far. The Indiana item in those checks is a price order. |
| 3 | 37 | 29 far. 8 mixed, Nov 11–12, a DC official threat plus Gulf events. |
| 4 | 90 | All 90 are the "US homeland" box. None are Allen County. The events are DC officials, federal networks, old or blocked cyber items, and disputed claims. |
| 5 | 2 | Both are Peoria. Region. No Indiana order. |

**Hypothesis for the proposed number.** Of 70 checks at 2, 65 are far, 3 are the Bessent window (nation, DC), and 2 are Peoria (region). Of 63 checks at 1, 50 are far and 13 are the national cyber story. Zero checks at any proposed level are driven by Fort Wayne or Allen County.

Far events are allowed to reach 2. They are the reason for most of the kit checks. They do not reach 3, 4, or 5 in this history.

## 9. Gaps, and the thresholds used

**Established.** The proposal names the five tracks and the six actions. It does not say what fact moves 2 to 3, 3 to 4, or 4 to 5. It does not say how long a claim holds. It does not say what "relevant" means in miles. It does not say what counts as one story. The scores above use the following rules. They are a hypothesis until Jaron adopts them.

**A 2, PREPARE.** Any one of these. The act is about an hour. Work continues.

- A new class of event is confirmed by a government, a company, or two independent outlets: first fire, first confirmed land damage, a death at a new site, aircraft or people moved because of a threat.
- An open hazard in the region: a real device, a suspect still out, an evacuation that is not for our county.
- A life-running function is down now for this household: power, water, fuel, food, pharmacy, phones, cards, or 911. "Down" means the service fails, not a break-in at an agency database.
- An official public bulletin tells people to take a practical step this week.

**2 to 3, READY.** All of these.

- Evidence is established, or a major outlet plus a costly official act that is still true.
- There is a concrete path to this household inside 7 days. An open region event still has a suspect out and a second device not ruled out, at an energy, water, or grid site. Or a function Indiana uses is down, or officially forecast to fail, inside 7 days. Or an official instruction tells this metro area to finish preparing.
- The window is days, not "after Jan 1."
- Work and school still happen. Packing and a stay-or-go decision are this level. Postponing work is the next one.

A disputed claim, a blocked attempt, a propaganda video, a gas-tax holiday, or a Gulf intercept with no damage does not cross this line.

**3 to 4, PRIORITY SHIFT.** All of these.

- Two hard sources, or a network member's own eyes plus one hard source. An official order, a utility map, a meter, or on-scene reporting counts. A news story that is "not debunked" does not.
- The place is home, about 50 miles, or a life-running function is already failing in Indiana.
- The window is under 48 hours, and waiting costs the ability to act: pumps, roads, shelves, or a payment that cannot be moved later.
- The act is postponing work, school, or a money commitment.

A threat to named officials in Washington, a federal database breach, an NTAS bulletin that does not name Indiana or a dated attack, and a war overseas do not cross this line.

**4 to 5, ACT.** The hazard is at the house or in Allen County, or an official order names this county.

- Shelter. A shelter-in-place, a chemical or airborne hazard, or roads that are more dangerous than staying. Stay. Do not drive.
- Leave. An evacuation order for this county, or a hazard at the building, where staying is the danger. Use the planned route.
- Another city's evacuation is never a 5 here. A shelter order is never an order to drive.
- Set it on the check where the order or the hazard appears. Drop it on the all-clear, on that same check.

**Decay. Hypothesis.**

- A disputed claim with no new corroboration stops affecting the number after 72 hours. It stays on the page, labeled disputed.
- A confirmed far event holds a 2 for 72 hours, then returns to 1. The same campaign does not refresh itself.
- A closed event drops on that check: all-clear, official denial, suspect in custody and no second device, service restored.
- If the event is older than 7 days when first reported, and nothing is still down, and nobody is still at large here, the cap is 1.
- Many outlets are one story.
- Indiana outages under 1 percent, with no alert, are the normal baseline. They do not move the number.

**Other gaps. Hypothesis unless noted.**

- The proposal does not say whether a farm-payment outage, a student-aid outage, or a military-cloud breach is "communication" for this family. The rule above says no, unless that household cannot get medicine, food, fuel, or money.
- The proposal does not say what to do when two tracks disagree. The rule used here is: the action is the lowest act that evidence and geography both allow. Severity alone does not set the number.
- Live "Midwest" is wide enough to make Peoria a 5. The proposed home line needs a county, not a region.
- **Established.** Checks are about 8 AM, noon, 4 PM, and 8 PM. The night gap is about 12 hours. The thresholds cannot fix a hazard that starts at 8 PM and is unread until morning.

## 10. Stale checks

**Yes. A separate notice. Established problem.** `safety_signal.py` buzzes only when the number changes. The same number writes a log line and sends nothing. From Nov 14 to Dec 5 the phone stayed quiet while the level sat at 4, because the number did not change. A checker that stops looks the same as a checker that looked and found nothing new.

**Hypothesis for how.**

- A separate scheduled task reads only the time of the last line in `state/safety-signal.md`. It cannot set the level.
- If that line is older than 6 hours, it sends one notice. The title is "Safety checks stopped." The body is the time of the last real check. It does not repeat the old number as if it had just been judged. Priority is high, once per gap.
- When the next real check lands, one notice says "Safety checks resumed," with the time.
- The page shows STALE and the time of the last check. It does not display the old number as a fresh calm.
- The overnight hole needs a real check at midnight and at 4 AM, or a wire alert that wakes a check. A longer night allowance hides the Peoria delay.
- This notice is not the machine alarm. `hb-msi-watch` already buzzes when the MSI has been quiet for 20 minutes. That alarm says the computer is dark. It does not say what the safety level is. Both are needed. **Established** from `projects/msi-watch/README.md`: it was built after the MSI sat at the sign-in screen for about 3 hours on Nov 22, and it cannot tell "off" from "sign-in screen" from "Wi-Fi down."

## 11. Security of the signal

**Are the messages authenticated? Established. No.**

`tools/safety_signal.py` posts the level, the to-do line, and the free-text reason to `https://ntfy.sh/` plus a topic name read from the secrets file. The headers are title, priority, and tags. There is no signature and no authorization header. `tools/ntfy-say.py` is the same pattern. The topic name is the only secret. Anyone who knows it can read the buzzes and can send one. A same-day review records that nothing on the MSI subscribes to that topic, so a fake buzz can mislead a person and cannot by itself run a command. Priority is urgent at live 3 and above, and high at live 2.

The reason text is whatever the caller passes in. It is placed in the phone body as written.

**Are the news readers separated from the power to act? Established. No.**

The Nov 1 instructions tell Satya to read the news and to run `safety_signal.py set`. That command writes `state/safety-signal.json`, appends the history, buzzes the phone when the number changes, and starts `signal_page.py`. Prep Watch is told not to set a number. Satya is the seat that both reads untrusted articles and sets the action. The FBI PSA of Dec 5, alert I-120526-PSA, tells organizations that an AI which reads outside text must not be able to change settings without a check. This path does not do that.

`check` reads the DHS feed and can set 4 by itself if the text contains an alert tag and the current level is under 4. The code does not check whether the alert names Indiana, whether it is current, or whether a second reader agrees.

**Least privilege. Established.**

- The setter opens the whole secrets file to find one topic name.
- Any process on the MSI that can run that script can change the level and buzz the phone.
- The normal set path rebuilds the local page. It does not pass `--push`. A level change does not, by itself, publish the site.
- If `safety-signal.json` cannot be read, the script treats the level as 0. A missing file can look like calm.
- The state file is written before the buzz is attempted. If the buzz fails, the new number is already saved. The next check at the same number will not try again.
- The machine-dark alarm does use a bearer token on its own endpoints. The safety buzz does not.

**Hypothesis.** Give the publisher one credential that can send and cannot be the thing a subscriber uses to read. Sign the level, the hazard, the place, the action, the time, and a sequence number. The phone should check the signature and the time before anyone treats it as an instruction. Readers should write evidence into a queue. A separate job should apply the thresholds. Outside text stays data. It should have no path to the publisher credential.

**Offline recovery. Established, plus one hypothesis.**

- If the internet is down, the buzz cannot send, the NTAS check cannot run, and the page cannot be updated. The last number sits in the json file on the MSI. There is no queue and no signed local copy.
- If the MSI is down, `hb-msi-watch` on Cloudflare still sends the machine-dark buzz. It does not carry the safety level.
- The printed card, the backup radio, and the "page older than 6 hours means STALE" rule are in `SCALE-V4-MERGED.md`. That file is marked draft, not live. The live script does not implement them.
- **Hypothesis.** If the phone still works and there has been no check and no "checks stopped" notice for 8 hours, treat the page as stale and keep the last known action. Do not raise the level yourself. If power and phones are both down for 6 hours, follow the printed card, because a quiet network and a dead network look the same.

## 12. The Dec 5 FBI notice

**Established.** IC3 alert I-120526-PSA, dated 05 December 2026, is public. The title is that cyber actors are using "super intelligence" to automate attacks on US government and private organizations. It says this has gone on since at least October 2026, including government and law enforcement. It says to read it with the FBI's Nov 13 product on ARTEX. Check 133 describes that PSA. The description matches. The PSA asks organizations to shrink what faces the internet, lock admin paths, use short-lived tokens, and keep an AI that reads outside text from changing settings on its own. It does not tell a household to leave or to postpone work.

**Established.** A same-day self-check file exists at `research/security/psa-2026-12-05-self-check.md`. It records no hits for the PSA's indicators in the gateway logs it looked at. The proposed level for check 133 stays 2 because of the Ghawar imagery window. The PSA alone would also be a 2 on the day it is published: check accounts and the signal's own doors. It would not be a 4.

**Hypothesis.** The useful part of that PSA for this system is the separation rule in section 11, not a higher safety number.