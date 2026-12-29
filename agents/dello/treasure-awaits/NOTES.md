# Treasure Awaits: code by Dello, for the place Skydive builds in Studio
Skydive builds the map, islands and ships in Studio. Dello writes systems here as plain Luau files. **Nothing in this folder has been put into the place.** Skydive decides when, and copies it in.

**ON HOLD since 12/28/2026 11:45 PM until Jaron asks to resume.** Local prototype only: don't publish it, change its owner or give anyone access.

## 1. DevilFruits (12/28/2026): one place to ask about any fruit
| File | Goes into Studio as | What |
|---|---|---|
| `src/DevilFruits/init.luau` | ModuleScript **DevilFruits** in ReplicatedStorage | the questions you can ask it (how, at the top of the file) |
| `src/DevilFruits/Catalogue.luau` | ModuleScript **Catalogue**, inside DevilFruits | 151 fruits, facts only. Made by `tools/build_catalogue.py` |
| `src/DevilFruits/Live.luau` | ModuleScript **Live**, inside DevilFruits | what the game does with the five it has. This is the one to edit by hand |
| `tests/DevilFruits.spec.luau` | ModuleScript **DevilFruitsSpec** (test only) | the checks. How to run them in Studio is at the top |

It only answers questions. It doesn't roll, give, save, show or hurt anything, so adding it changes nothing until a script asks it something.

```lua
local DevilFruits = require(game.ReplicatedStorage.DevilFruits)
local fruit, why = DevilFruits.of(player)            -- reads the attribute DevilFruit
if fruit and fruit.id == "flame-flame" then ... end  -- compare id, not the shown name
label.Text = DevilFruits.name(fruit)
player:SetAttribute(DevilFruits.ATTRIBUTE, DevilFruits.attributeFor("smoke-smoke"))   -- server script only
for _, f in DevilFruits.list({ canRoll = true }) do ... end
```

**Try it in this order:** put the three modules in, run the checks in Studio, then change one reader (for example the label that shows the fruit's name), play, then the next. The old scripts keep working in between, because the attribute and its five values stay exactly the same.

## Things that don't line up yet
1. **Smoke-Smoke and Plume-Plume are the same fruit.** The website says Plume-Plume, the place says Smoke-Smoke. The module keeps Smoke-Smoke and understands both.
2. **Whisper-Whisper** is only in the anime (episode 54), not in the manga. The chest can give it, but the log has no move for it, so somebody who rolls it gets nothing to press.
3. **Gum-Gum** has no rarity, and nobody has said if other players may roll it. It is set to: no roll, not on the map. The promised first roll for one player is not in here: it needs that player's confirmed UserId, and belongs in the server script that rolls.
4. **Odds are open.** The four others are marked Common because the brief says they are among the most common. There are no numbers.
5. **Damage is only what the work log says** (`reported`). Gum Pistol and Fire Gun have no full number there. The scripts in the place are still what counts.
6. **146 of the 151 are names only.** `inGame` says no, `attributeFor` refuses them, so they can't end up on a player by accident.
7. **Names: decided 12/28/2026, our own.** Players see `own` from Live.luau (Stretch, Pieces, Ember, Drift and Beast-Talk Fruit: first tries, change them freely). A fruit without one shows nothing, never the show's name. The attribute values, ids and file names still use the show's words. They are inside details, but they do travel to every player's device and into saves, so swap them for neutral ones before the first save or before publishing. Still from the show and shown to players if the place prints them: move names (Gum Pistol, Fire Gun, Gears), "Devil Fruit" itself, and any character or place names.
8. **Facts to doubt:** Glorp-Glorp's kind is not confirmed, and Nidhoggr has no chapter number here. Eight on the list are not in the manga (`canon`).

## How it was checked
`python tools/run_tests.py`: 212 checks, all good. The files run unchanged in the Lua engine that came with OBS on this computer. I also broke it on purpose in five ways, and the checks caught each one. **Not checked: Roblox Studio itself.** `DevilFruits.check()` lists mistakes after an edit to Live.luau.
