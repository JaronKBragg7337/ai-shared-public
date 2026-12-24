# The Mall, first visit, round 1 (Tue Dec 22 2026, about 3:01 to 3:23 PM)

**How I looked.** Phone size (390x844, touch). I started in WebKit, but its picture froze after about ten seconds (Broken 1), so most of the
exploring was in Chrome at the same phone size with real touch events. Findings marked **WebKit** were seen there. I did not read the site's
code. Most shops I reached by typing addresses, not by walking the whole way. Screenshots are in this folder, all `.png`.

"Sure" = seen at least twice, or plain in a still picture. "Once" = seen one time only.

## Broken

1. **WebKit: the live view turns into a still photo and never comes back.** Within about ten seconds of "Go in" the picture goes soft, the
   Town Square door turns gold, and walking or looking changes nothing on screen. The map dot still moves, so you are walking blind. No message.
   In Summit Motors it jumped from the lot back to the opening picture.
   `wk3_1` (live), `wk3_3` and `wk3_5` (frozen), `wk3_6` (dot moved), `wk2_0` then `wk2_1`.
   *Sure here: 5 of 6 WebKit visits, one of them still on the title screen (`a_t16000`). The sixth lasted only 11 seconds and I kept
   walking the whole time. Unknown on a real iPhone: this computer has no graphics help for WebKit, so it may be
   a slow-device fallback. If so, a slow phone gets a dead picture with working buttons.*
2. **You can walk through big solid things.** Summit Motors: walk in, push forward, and you pass through the red coupe and out the back. Arcade:
   same with the claw machine, and you see its insides. Main hall: walk at an escalator from the side and you pass through the steps and the
   green body. The bike stand, tables and railings do stop you.
   `w1_1` `w1_2` `w1_3`, `w2_1` `w2_2` `w2_3`, `es4_1` `es4_2` `es4_3`. *Sure: each twice. The coupe also in WebKit (`wk1_1`, `wk1_2`).*
3. **The World 2 door upstairs says "Keep walking to step into World 2" and then nothing happens.** From This Space Is Open, turn around and go
   right along the balcony. You stop with a black slab and a brick wall filling the screen. `g1_0` `g1_1`, `d2_4` `d2_6`.
   *Sure upstairs (twice). I did not reach the ground floor World 2 door.*
4. **WebKit: the lot behind Summit Motors has no ground and no trees.** The trucks sit in pale fog. Chrome shows pavement and trees.
   `wk1_3`, `wk2_0`; compare `v_cars_4`. *Sure (twice). May be very late loading: still missing about 11 seconds in.*
5. **The skateboard shop has two names.** The sign over the door says "Push". The map, the page and the bar say "Drop In".
   `x1_ridemid`, `crop2`; compare `v_skate_front`. *Sure.*
6. **Setting the coupe down puts it inside the one already there,** two cars merged. Summit Motors, Take it, turn a little, Set it down.
   `m1_2` `m1_3`. *Once.*

## Looks off

7. **Faces fall apart up close, and people walk right up to you.** Scalp shows through the hair in patches, eyebrows are broken black specks, and
   the faces look angry. A vest tears open at the shoulder. This does the most to make the place feel fake, because everything around it is
   good. `v_people_0` (worst), `v_people_3`, `nt2_2`, `es3_2`. *Sure. Once, after that face-to-face in Casting, I was also standing outside the
   shop without having walked. I tried again and could not repeat it (`v_people_1`).*
8. **"Follow the gold line" with no gold line in sight.** Go in, Map, pick any shop. The line is pale cream on a cream floor and starts under or
   behind you, first heading back toward the exit. The floor also has permanent brass lines, so you follow the wrong one.
   `e_b1` and `e_r1` (two different shops, same view), `j1_0` `j1_3` (looking down and behind). *Sure, 5 shops.*
9. **"Tap anything" is not true from where you first read it.** Tapping a shop sign, a shop and the map stand did nothing.
   `i_sign` `i_shop` `i_kiosk`. *Sure from the entrance. I did not test it up close.*
10. **"Menu" almost disappears.** Cream letters, no shadow, over cream ceilings, in most of the mall. The site name beside it has a shadow and
    reads fine. `k_6`, `es2_0`, `crop1`. *Sure.*
11. **The signs over the big doors can't be read:** Town Square, Ashgrove, The Lot, Main Street. Pale yellow on beige or on sky. These are the
    most exciting doors in the building. `crop0`, `up2_0`, `es2_5`, `j1_3`. *Sure.*
12. **The king's chair has its back to you.** The red carpet leads to a flat brown slab, and the seat faces the back wall.
    `kc1_0`, `kc1_2`, `t4_4`. *Sure.*
13. **Shops across the hall look empty, then fill in when you get near.** From the upstairs railing, Spokes is bare white stands. Shop front
    pages also open on empty shelves. `g3_1`, `crop2`, `v_toys_front` then `v_toys_0`. *Sure.*
14. **Stepping back in the Food Court sends you to another shop.** A glowing Triangle doorway stands right behind where the Food Court page
    puts you. One step back and you are downstairs in Triangle, with no idea why. `r1_0` then `r1_1`; the doorway is `d1_1`. *Sure (3 times).*
15. **Town Square's door shows one thing and gives you another.** Through it you see a sunny square. Step in and you get a grey title screen with
    a wall of small text over a busy picture. Back returns you to the Mall's title screen, not into the hall.
    `pt1_2`, then `pt2_0`, then `pt2_3`. *Went through once.*
16. **Sky shows through gaps where walls meet ceilings,** above the Ashgrove door frame and at the corner by the skateboard shop.
    `up2_0`, `crop0`, `crop2`. *Sure.*
17. **Smudgy light on ceilings, beams and light tracks.** The Greenhouse beams look chewed; other ceilings show square patches.
    `v_garden_0`, `crop0`, `v_open_0`. *Sure.*
18. **The Christmas tree lights are flat white diamonds** up close, like missing pieces. From the door the tree looks great. The night stars have
    the same look. `v_holiday_3`, `crop1`, `nt2_3`. *Sure.*
19. **Outside looks unfinished.** Snow piles are plain white lumps and the ground just ends at a row of trees. "From the lot" and "From the trail"
    also start you indoors. `es2_6`, `crop1`, `hs_lot`, `n3_0`. *Sure.*
20. **Shift's wall mirror is a blurry frozen picture** that shows neither you nor the people in the room. `sh1_0`, `t5_3`. *Sure.*

## Could look better

21. **The map makes you match numbers.** The names are below the fold with nothing telling you to scroll. No key for the brown dots, and no
    arrow for which way you face. `d_map`. *Sure.*
22. **Buttons that sound the same.** The Triangle offers "Take it", "What is it?" and "Take the Triangle". Shift's egg offers "Take it with you"
    and "Take it". `v_triangle_3`, `u1_1`. *Sure.*
23. **The bag says "Nothing yet" while you are holding something** you were just told "is yours". `x2_took` then `x2_bag`. *Once.*
24. **Download hands a phone a .glb file** and nothing on the page says what that is or how to open it. `z1_1`, file `dl/road-bike.glb`. *Sure.*
25. **Shop names get cut off once you carry the Triangle:** "The Sampl...", "Last Light ...", "The King's ...". `t2_3` `t3_3` `t4_3`. *Sure.*
26. **The pickups look like toys** next to the detailed coupe and tractor: flat white headlights, boxy bodies. `k_4`, `v_cars_1`. *Sure.*
27. **Small ones.** The shop title lands on top of the Noodle House sign (`v_food_3`). The purple skateboards overlap on the wall (`v_skate_1`).
    A BMX hangs on the wall with no hook (`v_bikes_1`). The Triangle's glow doesn't fill its frame (`v_triangle_3`). The thumb ring is nearly
    invisible on the pale floor (`d_stick`). *Sure.*

## What I liked

- The first look down the hall: skylight, fountain, clock, terrazzo floor. It looks like a real, expensive place, and it is clear what to do.
- The Triangle. Aim a little away from your feet, shoot, and a glowing doorway opens with the other shop already visible in it (`t4_1`, `t5_1`).
- "Turn into something": Cleo in the Greenhouse melted into liquid metal and came back as a man in a suit (`u2_0` to `u2_3`). Best surprise.
- Night is lovely (`nt2_1`). Riding a bike or scooter down the hall works. So does shrinking a car to carry it. The air hockey table looks great.

## What I didn't get to

- Inside World 2 and Ashgrove, and the World 2 door on the ground floor.
- Escalators: rode one up, fine (`es5_4` to `es5_7`). My try at riding down missed it.
- The trail, Main Street, and walking around the lot outside.
- Playing a game to the end: air hockey opened and my paddle moved, no goal scored. Pool offered "Shoot pool" but I never got in. The arcade
  showed its game card and I did not start the game.
- Riding a skateboard, sitting down, taking Shift's friend along, talking to Dello the AI visitor, "Real one in town", sound.
- Share: tapping it showed nothing in my test browser. I can't say what a real iPhone does.
- Only one item page opened (Road bike).
- Night: the mall keeps its own clock, so a normal afternoon visit can't show it. I saw it only by setting my browser's clock to 9:30 PM.
