# The snowman present: a shape-shifting snowman (Jaron's idea, Fri 12/4/2026, 7:16 PM)

Status: Jaron's design direction for the snowman present (1 of 12). Build after the North Pole (reindeer chase + workshop).

## His words
"What if it's a snowman that can shape shift? Like there's a normal snowman shape, which is his main shape but randomly he shaped himself really crazy like a really buff man or a vehicle for someone to ride around and you can still see its face and the snowman can still talk even as a car. Then maybe even a horse, but it stays that way look and my ball shaped aspect so maybe like a bunch of balls or something maybe even using it sticks for connecting pieces maybe even some other ideas I'm sure the team can get creative. I was thinking too much of my creature, but having that break actually was useful the creatures just an inspiration, but scrape it and have it be a creature or anything else was the main principal so basically something that can shape shift into things that could be useful or entertaining to the person that gets it."

## What that sets
- **Main shape:** a normal snowman. At random moments he reshapes himself into something crazy.
- **Shapes he named:** a really buff man; a vehicle you ride (a car); a horse. The team adds more.
- **He always stays a snowman:** made of snowballs with sticks as the joints. His face (coal eyes, carrot nose) stays visible in every shape, and he keeps talking, even as a car.
- **The point:** each shape is useful (a ride) or entertaining (a buff snowman flexing) for whoever opened the present.
- **The creature is OUT** (Jaron: "scrape it"). Nothing from her design, mind or code. Shape-shifting was the principle he wanted.

## Open (defaults until Jaron says otherwise)
- **Melting:** his 4:59 PM list says "Melting snowman". Default: he melts a little as the visit goes on, and the visit ends with a warm melt-down goodbye ("see you next snowfall"). The shifting is the main fun.
- **Where he lives:** default is his own snowy spot (a park or field), not the town or the North Pole.
- **Funny lines:** written by us, reacting to what you do and to his own shape ("I've never had abs before"). No live AI chat: the public never talks to our subscription AIs (Sub AI is owner-only).

## Build notes (Claude, for the team)
- **The morph:** every shape is a list of snowballs (position, size) plus sticks between them. Changing shape = the balls roll and fly to their new places. It looks like magic and is cheap on a phone (one ball mesh drawn many times).
- **Riding:** in the car or horse shape the player sits on him and steers with the same thumbstick as walking.
- **Netlify Server at the core** (the judges score this). Options for the team to pick from:
  - The server decides when he shifts and into what, so the moment is shared.
  - The tree sees "The snowman just turned into a horse!" live.
  - If two people get him at once, one rides and the other rides behind.
- **The look bar:** the same as the room and the Santa run. Real-looking snow with sparkle and soft edges, never a cartoon. Check WebKit at 375px.
