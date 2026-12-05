# The sledding present: an endless run with a high score (Jaron, Fri 12/4/2026, 9:14 PM)

Status: next after the North Pole and the snowman. Jaron: "possibly the top one cause it can be fast paced and challenging."

## His words
"after we see what the snowman one does I would like to see possibly the sled one cause that could be really good like really good possibly the top one cause it can be fast paced and challenging. And endless loop to keep a high score that people can try to beat. A leaderboard for it too? Like the workshop and speed for presents?"

## What that sets
- **Fast and challenging.** The run never ends: the hill keeps going and gets faster and harder until you crash.
- **Your score is how far you get,** and people try to beat the high score.
- **A leaderboard** for the sled, plus one for the workshop (most packed) and one for Santa's speed (delivering the presents).

## Build notes (Claude, for the team)
- **The run:** steer left and right with the same thumbstick. Trees, rocks, fences, jumps and gaps come faster the further you get. One big crash ends the run.
- **From ChatGPT's version** (CHATGPT-IDEAS-2026-12-04.md):
  - Tracks stay in the snow for later riders.
  - The best runs can show as see-through ghosts to race.
  - The hill looks over the town.
- **Netlify Server at the core:** the server checks every score, so nobody can fake one. It needs the run's seed, its length and a record of the steering inputs. The server holds the boards and sends a live line to the tree, like "Ivy just took #1 on the hill: 2,340 m".
- **One shared board system** for three boards: sled (best distance), workshop (most boxes in one shift, today and all time), and Santa (most night to spare when Christmas is saved).
- **Names on public boards:** kids play this, so filter the names (no swears or slurs). Keep names short.
- **No prizes,** only the board (contest rule and ours).

## Added Fri 12/4 9:19 PM (Jaron, plus an idea from home)
- **Two paths when the present opens:**
  - **Short path:** a relaxed ride down the hill that ends back at the tree. No score.
  - **Long path:** the endless slope, the challenge and the leaderboard.
- **Follow the ghost:** Jaron, "people could even follow the Ghost" and see the path someone took to get their spot. Show the top runs' ghosts with their line through the hill, so a player can learn the route.
- ~~Claude's note: a new hill each day~~ (replaced 9:20 PM by Jaron's mountain below).

## Added Fri 12/4 9:20 PM (Jaron): one big mountain with trails and hidden shortcuts
His words: "a pretty decently sized mountain where like there's multiple trails in past that could be taken even random hidden shortcuts that doing it overtime is the way you find it or just how gamers are when they randomly explore mess around."
- **ONE fixed mountain**, the same for everyone and every day, so what players learn sticks: trails, forks and hidden shortcuts (through trees, under a fallen log, over a hidden ramp) that people find by riding it again and again or by messing around.
- **The endless loop:** reach the bottom and a lift carries you back to the top, and the run goes on. Each lap is a bit faster, with more in the way. Score = total distance before you crash.
- **Ghosts teach the shortcuts:** follow the #1 ghost and you may see it duck into a shortcut you never knew was there.
- **Boards:** today and all time (today's board resets each day; the mountain doesn't change).
- **The short path** is one gentle trail from the top back to the tree.
- **Size on a phone:** a big mountain is a bigger build. Use baked light, simple far-away trees and loading in parts. It may need the larger build budget.

## Added Fri 12/4 9:59 PM (Jaron): the loop is a hidden seam, not a lift (the Seam Room trick)
His words: "Could we use our page idea? Like a certain spot throws them back at the top?... That spot can give an illusion but really it is teleporting you back to a certain spot. Directly at the top then would ruin the illusion from seeing start but if the length of the top to 'bottom' is long making random spots where people get teleported back to but at a higher spot could help with that?"
- **This replaces the lift.** Several hidden seam spots along the long trails each move the rider, without them noticing, back up to a different HIGHER spot (never the start). The run never stops, and you rarely ride the same stretch twice in a row.
- **Making the seam invisible (Claude, from the Seam Room):**
  - Put seams where the view is closed in: a tree tunnel, a cut through rock, under a snow bridge, a snow squall or a dip.
  - The few seconds before and after a seam must match: same slope, same trail width, same trees close by.
  - Keep speed, direction and the camera exactly as they were.
- **The far view must not jump.** A rider who drops back up would see the town below suddenly smaller. So the far view (sky, distant mountains, the town far below) stays put relative to the rider, or seams only sit where the far view is hidden.
- **Each pass is different:** obstacles are placed fresh on each pass and get denser the further you go, so a repeated stretch never plays the same.
- **Bonus:**
  - A medium mountain feels endless, which keeps the phone download small.
  - Hidden shortcuts can lead to secret seams.
  - Ghosts and the server's score check follow the same jumps.
  - Gamers who ride a lot may notice "wait, I've been here", and that is part of the fun of finding secrets.
