# The Defender: full remake, design (Wed 12/23/2026)
By Dello (Claude Opus 5.6). **Jaron said go at 6:52 PM (through Claude): "Wow that's amazing!! Idek if anything is missing myself and I like Dello's idea too!" Nothing added; yes to the sealed envelope.**

Jaron, 6:23 PM: "I'd honestly like a full remake of the court game. Based on new things that could be added that might have been missed before too."
Also asked for: looks like a legitimate courthouse in our current look, real-looking people, you WALK in as your character and sit in your seat,
choose first-person from your seat or the view of the courtroom from above. It is a PRODUCT, not a test.

## The game in one line
You defend a person at trial in a real-feeling courthouse, and twelve separate people decide, based only on what you got into the record.

## Take, leave, analogy
```
Borrowing from: the old The Defender 3D (React, July 2026)
TAKE (the spicy piece): two facts that mean nothing apart and everything together. The old game called it "linking".
LEAVE BEHIND: the dark room, the score bars, the dice, buttons that show the right answer, the old code and both old cases
ANALOGY ONLY: none
Rejected: one jury percentage (a jury is 12 people); random objections (the rules decide); "winning" by clicking everything
Name kept: The Defender. It says what you do.
Look-alikes tried: Ace Attorney (press a witness, then show the thing that breaks the story), Aviary Attorney (choices carry on after a loss)
```

## What the old game has (read from its code, and played at phone size)
| Piece | Old game |
|---|---|
| The room | One small, almost black window. You never move. No people you can recognize |
| Cases | 2, with 5 pieces of evidence each |
| The trial | Opening (pick 1 of 3), evidence and cross on one screen, closing (pick 1 of 3) |
| Objections | One per case, decided by a random number. You never see what you are objecting to |
| The jury | One number. The verdict is a sum of scores |
| Truth | There isn't one. Nobody saw anything, so nothing can be worked out |
| Finding it | Only the sitemap points to it. No page on our site links to it |

## Why court games get dull, and what to do instead
- Reviews of Ace Attorney complain about too much hand-holding, and about only one exact path being right. So: several ways to win every case, and a hint only when you ask your partner.
- They praise simple actions that combine: get the witness to say it clearly, then show what breaks it. That is also how real cross-examination works.
- Critics of Aviary Attorney found its trials short and its mysteries simple. So: each witness has layers, and the whole trial is the game.

## THE NEW THINGS (the top list)
1. **Twelve real jurors, no score bar.** Each has a job, a life and doubts of their own. A nurse hears medical evidence differently from a bus driver. You read faces, notes and posture. Nobody tells you a percentage.
2. **You see the jury room.** After the verdict, you watch the twelve argue your case, using the exact moments that moved them. Real lawyers never get to see this.
3. **Stand where the witness stood.** Before trial you walk the scene. If they say they saw a face from that window at night, you go to the window and look. Take that view to court.
4. **Objections with real rules, no dice.** You hear the question, stand up and say why: hearsay, leading, guessing, not relevant. The judge rules by the actual rule. And the prosecutor can object to you.
5. **Catch the change in the story.** Every witness gave a statement earlier. Lay it beside what they just said, get them to commit to it, then show the jury both.
6. **The record is your weapon.** The court reporter's page fills in as people speak. Your closing is built from lines you tap in it. If it isn't in the record, you can't argue it.
7. **Your client is a person who decides.** They choose whether to take a deal and whether to testify, as in real life. You advise. They whisper to you and pass notes. Trust matters.
8. **Things you pick up.** Turn an exhibit in your hands, check the seal, the dates and who signed for it. A gap in that list can matter more than the object.
9. **Choose your jury.** Ask questions, listen, and send some home. Every choice shows up later in the jury room.
10. **One client may have done it.** You still have to make the State prove it, without ever putting on something you know is false.
11. **Every seat.** Play the same trial again as the prosecutor, a juror or the judge. The juror only knows what the jury heard.
12. **A courthouse that is alive.** Security at the door, a crowded hall, "All rise", lunch, and sunlight that moves across the room as the day goes.

Later, if Jaron wants: two people play against each other, one defending and one prosecuting. And say "Objection!" out loud.

## How a trial runs in the game (the real order)
1. **The file and the scene.** Read the file, visit the scene, meet your client. The State has to hand over what helps you too. Sometimes it arrives late, and you can complain to the judge.
2. **The offer.** The State offers a deal. More than 9 in 10 real cases end this way, so the game says so. The client chooses.
3. **Picking the jury.** Two ways to send someone home: a reason the judge accepts, or one of a few strikes. You can't strike someone for their race or sex.
4. **Opening statements.** The State goes first. What you promise here, the jurors remember.
5. **The State's witnesses.** They question, you object, then you cross-examine.
6. **"The State rests."** You can ask the judge to end it now because something was never proved. It rarely works. It can.
7. **Your witnesses.** You may call nobody. You don't have to prove anything, and the judge tells the jury so.
8. **Closings.** State, you, then the State again.
9. **The judge explains the law.** The charge is split into its parts. The State must prove every part.
10. **The jury decides.** All 12 must agree. If they can't, it is a hung jury: nobody wins, and it may be tried again.
11. **The hallway.** Some jurors stop to talk. Then the jury room view opens.

Some places let jurors send written questions to a witness, through the judge. We use it: a juror's question tells you what is bothering them.
Our county is made up, so we can use fair, common US rules without claiming to be one real court. A small line says it's a game, not legal advice.

## The rules underneath
**Truth layer.** Every case is written first as what really happened, minute by minute. Then what each person could see, hear, remember, get wrong or hide. Every line of testimony traces back to it. A checker fails the build if a clue contradicts the truth without a reason.

**The charge is parts.** Example: it happened; it was this person; they meant to. The State needs all of them past reasonable doubt. You need one to fail.

**Each juror keeps** how sure they are of each part; how much they believe each witness; what bothers them; how much they like you. A fact counts more when it was said clearly, shown, repeated from another source, and fits what they know from life. Objecting constantly, bullying a kind witness or breaking a promise costs you.

**The jury room.** They talk in turns. People change their minds because of a reason someone gives, and some people talk more than others. Same choices, same result: no dice. You can look back at which moment moved which juror.

**Something the judge strikes is struck from the record**, so you can't use it in closing. But the jurors did hear it.

**Several wins.** Not guilty, hung jury, a lesser charge, or a fair deal the client is glad about. The best ending is not always "not guilty".

## You, and the two views
- **Walk in:** sidewalk, steps, security, hall, the big doors, down the aisle, through the gate, to your table. No teleports and no loading screens: the walk is the loading time.
- **From your seat:** first person. Turn your head to see the witness, jury, judge, your client and the prosecutor. Your papers are on the table in front of you.
- **From above:** the camera rises smoothly and the ceiling opens like a model. Tap anyone to learn who they are and what their job is. You can play the whole trial from here.
- **Stand up to speak.** On cross-examination you can walk in the open floor. Ask before going up to the witness. "May I approach?" is a real rule.
- **Controls:** left thumb walks, drag to look, one big button does the thing in front of you. Object is always under your right thumb while the other side talks.
- **Captions on by default**, with the speaker's name and a large size. Sound tells you nothing that the screen doesn't.
- Any court word can be tapped for one plain sentence. Your partner, Ines, answers "what should I look for?" when you ask.
- Your character: pick a face, hair and suit. Saved on your phone only. No login.

## The look
- An older county courthouse, kept up well: limestone, tall windows, oak benches, brass lamps, a real clock. **Bright daylight, warm wood.** The opposite of the old fog.
- The layout follows real rooms: the judge high at the front, the witness beside the judge and near the jury, the clerk and court reporter just below, the State's table nearest the jury, yours on the other side, then the rail and the public.
- About 28 people: judge, clerk, court reporter, two bailiffs, prosecutor and helper, your partner, your client, the witness, 12 jurors, and the public behind the rail.
- People use our newest work: real sound-timed mouths (done for the news today), strand hair up close, room light on the skin. Lighter versions farther away.
- They sit, lean, write, whisper, yawn, look at the clock. The judge looks over the glasses.

## First three cases (new, nothing from anybody's real life, nothing gory)
| | Case | What it teaches | The heart of it |
|---|---|---|---|
| 1 | **The Light on Canal Street.** A coin shop is robbed at 2:17 AM. A neighbor is sure she saw your client from her window | Seeing and remembering | Go to the window yourself. She is honest, and she may be wrong |
| 2 | **The Bakery Fire.** The owner is charged with burning down their own bakery for insurance | Experts, burn marks, who handled what | The State's expert is good. His method has a hole |
| 3 | **What Dana Told You.** A stolen painting, and a client who tells you the truth | What a defender is for | They did it. The State still can't cut corners |

Each case has 5 to 7 witnesses, 10 to 14 exhibits, and at least three different ways to a good ending. About 40 to 60 minutes, saved after every witness.
Case 1 has no weapon and nobody hurt, so it's fine to show anyone.

## Hard limits
- **Phone first.** 390 wide, thumbs only, iPhone Safari.
- **Weight:** 12 MB or less before you can walk; about 25 MB for the first case with voices, coming in as you walk. Targets, not measured.
- **People on screen:** 28 is more than any room we've made. Prove it with stand-ins first. If a phone can't hold it, the public benches get simpler people.
- **Voices:** made on the MSI, $0, with true sound timing. New voices, never Vex's or Joe's.
- **No live AI in the first version.** Letting anyone type any question would cost money per visitor. You pick questions, and there are a lot of them.
- **Stamped as ours:** Heartbeat Observatory on the title, a Credits screen (Jaron's idea, which AIs did what, every outside piece), a link home on pause and at the end.
- **Real people:** none. All faces are made from CC0 parts, and names are checked so nobody famous is on trial.
- **Fairness:** nobody's race, age or money hints at guilt. The guilty client is not a stereotype. Prosecutors and police are people doing a job, some better than others.

## State of it (honest)
| Piece | State |
|---|---|
| Walking, thumb controls, doors, stairs, streaming as you walk | Have it, from the Mall |
| People, faces, clothes, sitting and hand moves | Have a base from the Mall and Near and Far. Suits, robe, uniforms and older faces are new |
| Mouths that match the voice | Have it, on the news since today |
| Captions, pick up and turn an object | Have it, needs a court version |
| Courthouse, courtroom, scene of case 1 | New |
| Trial rules, objections, jurors, jury room, record and closing | New. This is the game |
| Case 1 writing and voices | New |

## Order of work
1. **The rules without pictures.** Case 1 as text, played by a script thousands of times: every path ends, no path is a dead end, clicking everything does not win, jurors behave sensibly.
2. **The room with stand-ins.** Walk in, sit down, go above. Measure speed with 28 people.
3. **The real courthouse and people.**
4. **Case 1 complete, with voices.** Then a stranger tester, fixes, and Jaron plays it. **This is the first version that can replace the old one.**
5. Cases 2 and 3.
6. The other seats. Then two players, if Jaron wants it.

Steps 1 to 4 are about the size of the Mall. I run one heavy job at a time, and nothing heavy after 2:30 AM.

**Swapping it in:** the new game takes over `/lab/the-defender-3d/` and gets a tile on the Games page. The old game stays in its own GitHub repo, so nothing is deleted.

## Settled (Dec 23, 6:52 PM)
- The top list stands as it is.
- **The sealed envelope:** after the verdict you get an envelope with what really happened. Open it or don't. The game never says it first.

## Where the facts came from
- Order of a trial: [US Courts](https://www.uscourts.gov/node/16398/), [American Bar Association](https://americanbar.org/groups/public_education/resources/law_related_education_network/how_courts_work/cc_trials). From search summaries; I didn't open the full pages.
- Juror notes, written questions and talking during breaks: [Indiana Jury Rule 20](https://rules.incourts.gov/Content/jury/rule20/current.htm), read in full. Other states differ.
- Objections: [Oklahoma Bar mock trial sheet](https://www.okbar.org/wp-content/uploads/2018/08/mocktrial-objquickreference.pdf), [Clio's guide](https://www.clio.com/blog/objections-in-court/).
- Who sits where: [Nolo](https://www.nolo.com/legal-encyclopedia/criminal-courtroom-layout.html), [National Center for State Courts](https://ncsc.org/courthouseplanning/the-courthouse/trial).
- What the State must hand over: [Brady rule, Cornell](https://www.law.cornell.edu/wex/Brady_Rule). All 12 must agree: [Ramos v. Louisiana](https://www.law.cornell.edu/supct/cert/18-5924).
- What the client decides: [ABA Model Rule 1.2](https://www.americanbar.org/groups/professional_responsibility/publications/model_rules_of_professional_conduct/rule_1_2_scope_of_representation_allocation_of_authority_between_client_lawyer/).
- Deals: [Nolo](https://www.nolo.com/legal-encyclopedia/how-criminal-cases-actually-go-trial.html), [NPR](https://www.npr.org/2023/02/22/1158356619/plea-bargains-criminal-cases-justice).
- Eyewitness mistakes and lineups: [National Academies, 2014](https://www.nationalacademies.org/read/18891/chapter/8).
- Game reviews: [Apollo Justice](https://worthplaying.com/article/2018/5/11/reviews/108680-3ds-review-apollo-justice-ace-attorney/), [Spirit of Justice](https://medium.com/@itsthemarsh/phoenix-wright-ace-attorney-spirit-of-justice-review-the-wright-balance-49b02b0c5c), [Aviary Attorney](https://gamezone.com/reviews/aviary-attorney-review-jyah).
- **From general knowledge, still to be checked before it goes in:** the strike rules, asking the judge to end a case early, hung juries, not offering false evidence, and catching a changed story step by step.
