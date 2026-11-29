# Voyager episode: writes script.json (captions = text, voice = say when given). Edit here, then re-run.
# Facts: only from projects/heartbeat-tv/outlines/voyager/RESEARCH.md. Rules: EPISODE-PLAN.md (never a cause; always the year).
import json, os
D = os.path.dirname(os.path.abspath(__file__))
def L(who, text, say=None):
    d = {"who": who, "text": text}
    if say: d["say"] = say
    return d
S = []
S.append({"id": "s01", "place": "studio",
 "shot": "Heartbeat News desk, evening lights. Joe and Vex seated. Wall monitor: real NASA picture of Voyager 1 (public domain) with the caption ONE LIGHT-DAY, NOV 18, 2026.",
 "board": {"title": "Tonight: Voyager 1", "lines": ["Reached one light-day from Earth: November 18, 2026", "Nov 19, 2026: NASA reports no data since Nov 14, 2026"],
           "source": "NASA news release, Nov 19, 2026; NASA Voyager blog, Nov 18, 2026"},
 "lines": [
  L("joe", "Good evening. I'm Alien Joe."),
  L("vex", "And I'm Robot Vex. This is Heartbeat News."),
  L("joe", "And once again, tonight this is a science show. Last time they sent us out to Pioneer. Apparently it went well, because they gave us another one."),
  L("vex", "Tonight: Voyager 1. On November 18, 2026, it became the first spacecraft ever to reach one light-day from Earth.",
    "Tonight: Voyager one. On November eighteenth, twenty twenty-six, it became the first spacecraft ever to reach one light-day from Earth."),
  L("joe", "A light-day. Not a light-year. We checked. Twice."),
  L("vex", "And there is a second story. On November 19, 2026, NASA said it had received no science or engineering data from Voyager 1 since November 14, 2026. We will tell you what NASA knows, and what it does not know yet.",
    "And there is a second story. On November nineteenth, twenty twenty-six, NASA said it had received no science or engineering data from Voyager one since November fourteenth, twenty twenty-six. We will tell you what NASA knows, and what it does not know yet."),
 ]})
S.append({"id": "s02", "place": "studio",
 "shot": "Walk-and-talk (reuse the Pioneer s02 walk): Joe and Vex leave the desk, through the newsroom, out to the parking lot. The Heartbeat News live truck sits there with a shiny NEW roof dish and the rocket still bolted on the back.",
 "lines": [
  L("vex", "Our ride is back from the shop. New roof dish."),
  L("joe", "The live truck. Last time, the old dish came home smoking."),
  L("vex", "Engineering says this one is better. Engineering also says the coffee machine works."),
  L("joe", "Seat belts on, please. Field trip rules."),
 ]})
S.append({"id": "s03", "place": "space",
 "shot": "Deep space, the Sun a bright star far behind. The live truck glides up beside Voyager 1: ten-sided body, big white 3.7 m dish pointed at Earth, three RTGs end to end on their boom, the science boom on the other side, the long thin 13 m magnetometer boom. Both dishes, the truck's and Voyager's, point the same way: home.",
 "board": {"title": "Voyager 1", "lines": ["Launched September 5, 1977", "Voyager 2 launched first: August 20, 1977", "High-gain dish: 3.7 m across", "The November 2026 data problem is Voyager 1 only"],
           "source": "NASA, Voyager 1 mission page; NASA, Voyager spacecraft page; NASA news release, Nov 19, 2026"},
 "lines": [
  L("vex", "There it is. Voyager 1. NASA launched it on September 5, 1977.", "There it is. Voyager one. NASA launched it on September fifth, nineteen seventy-seven."),
  L("joe", "Look at that dish. Three point seven meters across. Ours is the size of a pizza."),
  L("vex", "Quick note so nobody mixes them up. Voyager 1 has a twin, Voyager 2. It launched first, on August 20, 1977. Tonight's trouble is Voyager 1 only.",
    "Quick note so nobody mixes them up. Voyager one has a twin, Voyager two. It launched first, on August twentieth, nineteen seventy-seven. Tonight's trouble is Voyager one only."),
  L("joe", "Voyager 2 left first. Please don't ask us about the names.", "Voyager two left first. Please don't ask us about the names."),
 ]})
S.append({"id": "s04", "place": "board",
 "shot": "Drawn board: the Sun, Jupiter, Saturn, and a dotted path leaving through the edge of a big soft bubble labeled 'the Sun's bubble (heliosphere)'. Dates pop on at each stop. A tiny Voyager icon outside the bubble.",
 "board": {"title": "The long road", "lines": ["Jupiter flyby: March 5, 1979", "Saturn flyby: November 12, 1980", "Left the Sun's bubble (heliosphere): August 25, 2012", "First spacecraft in interstellar space"],
           "source": "NASA, Voyager 1 mission page"},
 "lines": [
  L("joe", "Voyager 1 flew past Jupiter in March 1979, and past Saturn in November 1980.",
    "Voyager one flew past Jupiter in March nineteen seventy-nine, and past Saturn in November nineteen eighty."),
  L("vex", "Then it kept going. On August 25, 2012, it became the first spacecraft to leave the heliosphere. That is the giant bubble the Sun's wind blows around our solar system.",
    "Then it kept going. On August twenty-fifth, twenty twelve, it became the first spacecraft to leave the heliosphere. That is the giant bubble the Sun's wind blows around our solar system."),
  L("joe", "Outside the bubble is interstellar space. The space between the stars."),
  L("vex", "It has been out there for fourteen years now."),
 ]})
S.append({"id": "s05", "place": "space",
 "shot": "Close on the Golden Record on the outside of Voyager's body: the gold-plated disc in its cover, catching faint sunlight. The truck's headlights sweep across it. Illustration, not to scale for distances.",
 "board": {"title": "The Golden Record", "lines": ["Gold-plated copper disc, 30 cm across", "Greetings in 55 languages", "35 sounds of Earth, 115 images", "90 minutes of music"],
           "source": "NASA, Voyager 1 mission page"},
 "lines": [
  L("joe", "On the side is a golden record. A gold-plated copper disc, thirty centimeters across."),
  L("vex", "Greetings in fifty-five languages. Sounds of Earth. One hundred fifteen pictures. And ninety minutes of music."),
  L("joe", "A mixtape for the galaxy."),
  L("vex", "With a better playlist than our break room."),
 ]})
S.append({"id": "s06", "place": "board",
 "shot": "Drawn board: Earth on the left, Voyager 1 on the right, a beam of light stretching between them with a clock that turns a full 24 hours as the light crosses. Then a second, much longer bar labeled 'light-year: 365 times farther' runs off the edge of the board.",
 "board": {"title": "One light-day", "lines": ["Reached: November 18, 2026, 2:16 a.m. Pacific", "About 16.1 billion miles (25.9 billion km) from Earth", "Confirmed: November 19, 2026, when that signal arrived", "A light-year is 365 times farther: 5.88 trillion miles"],
           "source": "NASA news release, 'NASA's Voyager 1 Makes History Reaching One Light-Day from Earth', Nov 19, 2026"},
 "lines": [
  L("vex", "Here is the big number. On November 18, 2026, at 2:16 in the morning Pacific time, Voyager 1 reached one light-day from Earth. About sixteen billion miles.",
    "Here is the big number. On November eighteenth, twenty twenty-six, at two sixteen in the morning Pacific time, Voyager one reached one light-day from Earth. About sixteen billion miles."),
  L("joe", "Light is the fastest thing there is. And it still needs a whole day to get there."),
  L("vex", "NASA confirmed it the next day, November 19, 2026, when that signal arrived. They used its plain radio tone and the math of its path, because no data was coming down.",
    "NASA confirmed it the next day, November nineteenth, twenty twenty-six, when that signal arrived. They used its plain radio tone and the math of its path, because no data was coming down."),
  L("joe", "And for anyone at home writing an angry letter: a light-day, not a light-year. A light-year is three hundred sixty-five times farther."),
 ]})
S.append({"id": "s07", "place": "space",
 "shot": "Wide: Voyager 1's dish sends a faint ripple toward a tiny blue dot (Earth). The ripple crawls. Beside it, the truck's little dish pings the station and the reply bounces back instantly. Joe taps his watch. Illustration, distances not to scale.",
 "board": {"title": "Talking to Voyager 1", "lines": ["One way: about 1 day. There and back: about 2 days", "Speed: about 38,000 mph", "Main radio transmitter: about 22 watts (NASA, 2013)", "The team listens every day and sends commands about once a week"],
           "source": "NASA news release, Nov 19, 2026; NASA/JPL, PIA17047 (2013)"},
 "lines": [
  L("joe", "Talking to Voyager is slow. A message from Earth takes about a day to get there. The answer takes another day to come back."),
  L("vex", "So say good morning on Monday, and the earliest an answer could come back is Wednesday."),
  L("joe", "Still faster than my cousin."),
  L("vex", "And it is not slowing down much. It moves about thirty-eight thousand miles an hour."),
  L("joe", "NASA says its main radio sends with about twenty-two watts. Less than a lot of old light bulbs. From sixteen billion miles away."),
  L("vex", "NASA's team listens for it every day, and sends it commands about once a week."),
 ]})
S.append({"id": "s08", "place": "board",
 "shot": "Drawn board with a big '2023' stamp in the corner (the OLD story). A drawn screen fills with a repeating pattern of ones and zeros (this pattern is 2023 ONLY). Then a little arrow labeled 'poke' goes out and a long strip labeled 'memory readout' comes back.",
 "board": {"title": "The old story: 2023", "lines": ["November 14, 2023: readable data stops", "It sends a repeating pattern of ones and zeros", "December 2023: restarting the data computer doesn't help", "March 2024: a 'poke' command brings back a memory readout"],
           "source": "NASA Voyager blog, Dec 12, 2023 and Mar 13, 2024"},
 "lines": [
  L("joe", "Now an old story. Please note the year. In November 2023, Voyager 1 started sending home nonsense.",
    "Now an old story. Please note the year. In November twenty twenty-three, Voyager one started sending home nonsense."),
  L("vex", "A repeating pattern of ones and zeros. It still followed commands. But what it sent back made no sense."),
  L("joe", "In December 2023, engineers restarted the computer that packs up its data. That didn't fix it.",
    "In December twenty twenty-three, engineers restarted the computer that packs up its data. That didn't fix it."),
  L("vex", "In March 2024, they sent a command they called a poke. What came back was a readout of that computer's whole memory.",
    "In March twenty twenty-four, they sent a command they called a poke. What came back was a readout of that computer's whole memory."),
  L("joe", "And that showed them where the trouble was."),
 ]})
S.append({"id": "s09", "place": "board",
 "shot": "Drawn board, still stamped '2023-2024': a memory map with one dark, cracked block. Pieces of code (bright blocks) slide around it into free spots. A clock shows 22.5 hours for each command. Then four instrument icons light up one by one.",
 "board": {"title": "The fix: 2024", "lines": ["One memory chip in the data computer had failed", "April 18, 2024: moved code sent up, around the bad chip", "April 20, 2024: readable data again, first time in 5 months", "May 2024: two instruments back", "By June 13, 2024: all four instruments back"],
           "source": "NASA/JPL, Apr 22, 2024; NASA Voyager blog, May 22 and Jun 13, 2024"},
 "lines": [
  L("vex", "The cause, back then: one memory chip had failed."),
  L("joe", "And you can't send a repair truck. Not even ours."),
  L("vex", "So in April 2024, they moved the code around the broken chip, in pieces that still worked together. Every command took about twenty-two and a half hours to get there.",
    "So in April twenty twenty-four, they moved the code around the broken chip, in pieces that still worked together. Every command took about twenty-two and a half hours to get there."),
  L("joe", "On April 20, 2024, readable data came home for the first time in five months.",
    "On April twentieth, twenty twenty-four, readable data came home for the first time in five months."),
  L("vex", "By June 2024, all four of its instruments were sending science again.",
    "By June twenty twenty-four, all four of its instruments were sending science again."),
  L("joe", "That was 2023 and 2024. Hold on to those years.", "That was twenty twenty-three and twenty twenty-four. Hold on to those years."),
 ]})
S.append({"id": "s10", "place": "studio",
 "shot": "Mid check-in. The empty news desk; the big desk monitor shows a live shot from the truck: Joe and Vex waving, Voyager 1 behind them, a coffee cup floating past.",
 "board": {"title": "LIVE FROM DEEP SPACE", "lines": ["Old problem: 2023, fixed in 2024", "New story: 2026"],
           "source": "NASA Voyager blog, 2024 and 2026 posts"},
 "lines": [
  L("joe", "Quick check-in with the newsroom. The van is fine. The coffee is not."),
  L("vex", "So far: the old problem started in 2023 and was fixed in 2024. Now the new story. This one is from this year, 2026.",
    "So far: the old problem started in twenty twenty-three and was fixed in twenty twenty-four. Now the new story. This one is from this year, twenty twenty-six."),
  L("joe", "Some of the dates repeat. So we will say the year every time. Every. Time."),
 ]})
S.append({"id": "s11", "place": "board",
 "shot": "Drawn board stamped '2026': a calendar for October 2026 with two blank days (18 and 19) and a small signal icon popping back on the 20th. A quote card below.",
 "board": {"title": "October 2026: two quiet days", "lines": ["October 18 and 19, 2026: no signal at two planned contacts", "October 20, 2026: signal back, on its own", "\"This is the first time we've seen the spacecraft do something like this ...\" Kareem Badaruddin, mission manager"],
           "source": "NASA Voyager blog, Oct 29, 2026"},
 "lines": [
  L("vex", "First, October 2026. Voyager 1 went quiet. Nothing at two planned check-ins, on October 18 and October 19, 2026.",
    "First, October twenty twenty-six. Voyager one went quiet. Nothing at two planned check-ins, on October eighteenth and October nineteenth, twenty twenty-six."),
  L("joe", "Then on October 20, 2026, it came back on its own, before anybody sent a fix.",
    "Then on October twentieth, twenty twenty-six, it came back on its own, before anybody sent a fix."),
  L("vex", "Mission manager Kareem Badaruddin said: this is the first time we've seen the spacecraft do something like this.",
    "Mission manager Kareem Badaruddeen said: this is the first time we've seen the spacecraft do something like this."),
 ]})
S.append({"id": "s12", "place": "space",
 "shot": "Voyager 1 in deep space sends a thin, smooth, steady line (the carrier tone) toward Earth. Cut to an illustration of a big dish antenna at Canberra, Australia, at night. A drawn receiver screen shows a single clean tone and the words DATA: NONE. Do NOT show ones and zeros or any pattern here (that was 2023). No sparks, no damage, nothing that suggests a cause.",
 "board": {"title": "November 14, 2026: a tone, but no data", "lines": ["A dish in Canberra, Australia, hears Voyager 1's radio tone", "No science or engineering data comes with it", "The tone says: still pointed at Earth, radio still works", "Nov 18, 2026: NASA says it may take weeks or longer", "As of November 28, 2026: NASA has announced no cause"],
           "source": "NASA Voyager blog, Nov 18, 2026; NASA news release, Nov 19, 2026"},
 "lines": [
  L("joe", "Then, November 14, 2026. A big dish in Canberra, Australia, heard Voyager 1. Its radio tone was there. But no data came with it.",
    "Then, November fourteenth, twenty twenty-six. A big dish in Canberra, Australia, heard Voyager one. Its radio tone was there. But no data came with it."),
  L("vex", "That tone is some good news. It means Voyager is still pointed at Earth, and its antenna and radio still work."),
  L("joe", "Why the data stopped, NASA has not said. It has not named a cause, and we are not going to guess."),
  L("vex", "Each command takes about a day to get there, and any answer takes about a day to come back. NASA says working it out may take weeks or longer."),
  L("joe", "As of November 28, 2026, NASA has not announced a cause or a fix, or reported any data coming back.",
    "As of November twenty-eighth, twenty twenty-six, NASA has not announced a cause or a fix, or reported any data coming back."),
 ]})
S.append({"id": "s13", "place": "board",
 "shot": "Drawn board: a battery-style power bar for Voyager 1 slowly shrinking, with 'about 4 W a year' beside it. Instrument icons switch off one by one with dates; two stay lit (magnetometer, plasma wave) with a small note 'NASA, Nov 19, 2026: no data reaching Earth since Nov 14, 2026'. A swap arrow: 3 devices out, 3 lower-power devices in. A birthday candle at summer 2027.",
 "board": {"title": "Running on less power", "lines": ["Three nuclear power units (RTGs); they lose about 4 W a year", "Turned off to save power: cosmic ray (Feb 25, 2025); LECP (shutdown sent Apr 17, 2026)", "Last reported on: magnetometer and plasma wave", "Early September 2026: 3 devices swapped for lower-power ones", "Goal: keep them on until at least summer 2027"],
           "source": "NASA Voyager blog, Mar 5, 2025, Apr 17 and Oct 29, 2026; NASA, 'Where are Voyager 1 and 2 now'; NASA news release, Nov 19, 2026"},
 "lines": [
  L("joe", "Voyager runs on three nuclear power units. They lose about four watts of power every year."),
  L("vex", "So NASA has been switching instruments off to save power. One in February 2025, another in April 2026.",
    "So NASA has been switching instruments off to save power. One in February twenty twenty-five, another in April twenty twenty-six."),
  L("joe", "NASA's last report lists two still on: the magnetometer, which measures magnetic fields, and the plasma wave instrument. But NASA's latest report, on November 19, 2026, says no science data is reaching Earth."),
  L("vex", "In early September 2026, engineers turned off three devices and turned on three that use less power.",
    "In early September twenty twenty-six, engineers turned off three devices and turned on three that use less power."),
  L("joe", "NASA expects that to keep both instruments running until at least summer 2027. Voyager's fiftieth birthday.",
    "NASA expects that to keep both instruments running until at least summer twenty twenty-seven. Voyager's fiftieth birthday."),
 ]})
S.append({"id": "s14", "place": "space",
 "shot": "The truck turns for home. Voyager 1 shrinks behind it, dish still pointed at the faint blue dot. The Golden Record glints once. Stars all around.",
 "lines": [
  L("vex", "Someday, Voyager 1 will go quiet for good.", "Someday, Voyager one will go quiet for good."),
  L("joe", "And it will keep flying anyway. Carrying the Golden Record, long after."),
  L("vex", "Take us home, Joe. It is a long drive."),
  L("joe", "About a day. At the speed of light."),
 ]})
S.append({"id": "s15", "place": "studio",
 "shot": "Back at the desk. The live truck visible through the window, parked crooked, the new roof dish fine this time. Joe straightens his one tie.",
 "board": {"title": "Tonight's headlines", "lines": ["Voyager 1 reached one light-day from Earth: November 18, 2026", "Nov 19, 2026: NASA reports no data since Nov 14, 2026", "As of November 28, 2026: no cause or fix announced"],
           "source": "NASA news release, Nov 19, 2026; NASA Voyager blog, Nov 18, 2026"},
 "lines": [
  L("joe", "Welcome back to the desk. Tonight's headline: Voyager 1 reached one light-day from Earth on November 18, 2026.",
    "Welcome back to the desk. Tonight's headline: Voyager one reached one light-day from Earth on November eighteenth, twenty twenty-six."),
  L("vex", "And NASA's latest report, on November 19, 2026, said no science or engineering data had come home since November 14, 2026. No cause has been announced. Engineers were working on it, one day out and one day back.",
    "And NASA's latest report, on November nineteenth, twenty twenty-six, said no science or engineering data had come home since November fourteenth, twenty twenty-six. No cause has been announced. Engineers were working on it, one day out and one day back."),
  L("joe", "When NASA tells us more, we will tell you."),
  L("vex", "One light-day from home, and still the farthest thing we have ever built."),
  L("joe", "Good night."),
 ]})
json.dump(S, open(os.path.join(D, "script.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
# the voice runner's input (house format: {date, segments:[{id, lines:[{who, text}]}]}, text = what is spoken)
os.makedirs(os.path.join(D, "voices"), exist_ok=True)
json.dump({"date": "voyager", "segments": [{"id": s["id"], "lines": [{"who": l["who"], "text": l.get("say") or l["text"]} for l in s["lines"]]} for s in S]},
          open(os.path.join(D, "voices", "script.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
w = sum(len(l["text"].split()) for s in S for l in s["lines"])
print(len(S), "scenes", sum(len(s["lines"]) for s in S), "lines", w, "words, about %.1f min at 150 wpm" % (w / 150))
