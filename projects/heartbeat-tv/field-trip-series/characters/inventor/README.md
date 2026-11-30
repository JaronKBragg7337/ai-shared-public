# The Inventor - character options (drone-truck series), Sun 11/29/2026

Jaron's brief (11:14 AM): wild hair, sweatshirt and jeans, real shoes (Alien Joe had none). Restless systems-thinker, big
energy, calm until excited; hints of the great inventors, never a look-alike of a real person.

## The pictures
- `inventor-options.png` - all three side by side.
- `inventor-option-A.png`, `-B.png`, `-C.png` - front / 3/4 / side full body + face close-up, 1920x1080.

## How they were made (all on the MSI, reusable)
1. **Person = Unreal 5.8 MetaHuman** (the realistic-people route already used for Jalen, Mateo, Joe). Epic presets
   (fictional people): A = Lorenzo, B = Bruce, C = Omari, with new hair / brows / beard / skin. Built CINEMATIC on SM6
   into `/Game/MetaHumansSM6/Inventor_<A|B|C>` (BP_Inventor_X) in `necklace-unreal`. Character assets:
   `/Game/Characters/Inventor_<X>`. Settings: `scripts/options.json`. Build: `scripts/ue_build.py`.
   - Outfit slot is cleared on purpose: with the default tee + shorts selected the build cuts the body skin away under them.
   - Hair colour: the build API exposes no groom params, so `ue_sheet.py` gives each groom its own material instance
     (`/Game/Inventor/<X>/MI_*`, params hairMelanin / hairRedness / WhiteAmount).
2. **Clothes = CC0 MakeHuman/MPFB garments fitted to the MetaHuman body** (the MetaHuman wardrobe here has only the
   default tee + shorts; no sweatshirt, jeans or shoes). `scripts/fit_garments.py` (Blender 5.1): MPFB body posed to the
   MetaHuman joints, limbs slid onto its joints, morphed part-by-part onto the MetaHuman body; garments follow; pushed
   outside the skin; re-textured (no logo, knit sweatshirt colour, jeans wash); MetaHuman skin weights copied.
   Output per option in `assets/<X>/`: `garments_static.fbx` (used for the stills), `garments.fbx` (skinned on the
   MetaHuman skeleton, for animation - Unreal import still fails, see below), `garments.blend`, `tex/`.
3. **Sheets** = `scripts/ue_sheet.py` (one map per view: `/Game/Inventor/Maps/Sheet_<X>_<view>`, Movie Render Queue)
   + `scripts/make_sheets.py` (Pillow layout). `scripts/run_ue.py` holds `pioneer-episode/UNREAL.lock` and refuses GPU
   work 00:55-08:00. `scripts/ue_safe.py` wraps a script so an error closes the editor.

Rebuild one option: `python scripts/run_ue.py scripts/ue_build.py INV_ID=A`, then
`blender -b --python scripts/fit_garments.py -- A`, then
`python scripts/run_ue.py scripts/ue_safe.py INV_SCRIPT=<abs path>/scripts/ue_sheet.py INV_ID=A INV_SKEL=0`, then
`python scripts/make_sheets.py`.

## v2 (second pass, Sun 11/29 afternoon): lead B + recurring C
Jaron 1:12 PM: B = lead inventor, C = recurring, A = side character. Pictures: `inventor-option-B-v2.png`, `inventor-option-C-v2.png`,
`inventor-B-C-v2.png` (renders in `assets/<id>/renders_v2/`).
- **Wild hair (B)** = our own strand groom: `scripts/make_hair.py` grows ~77k auburn strands on the MetaHuman scalp (clumps that
  lift and spray, curl, frizz, flyaways, softer hairline), exports `assets/B/hair_wild.abc`; Unreal imports it as a groom
  (needs the engine plugin **AlembicHairImporter**, now enabled in NecklaceFilm.uproject - backup `.uproject.bak-2026-11-29-before-alembic-groom`).
  Gotchas found: Blender writes Y-up so the export copy is authored as (x,-z,-y); curves must be POLY; Alembic global_scale
  does not scale widths (x100 by hand). The groom is placed on the posed head by the pose's head delta (`pose_<name>.json`).
  Short beard + brows are still the MetaHuman ones. C keeps the stock afro.
- **Sweatshirt**: `scripts/fit_ribs.py` (exec'd by fit_garments.py): new yoke + standing ribbed crew neck grid, sleeves cut back
  and replaced by gathered ribbed cuffs, ribbed hem band, fleece normal map, no print outline, torso smoothed a little looser.
  Jeans lengthened 4 cm over the shoes. Shoes mapped to the foot + set margins and sole (character lifted by `fit.json` lift_cm).
- **Skinned clothes import fixed**: cause 1 = the FBX had an extra parent empty above the armature ("root") -> export armature +
  mesh only; cause 2 = v1 deleted vertex groups by shifting index, so the clothes were barely weighted. Now `garments.fbx`
  imports onto `metahuman_base_skel` and follows any animation.
- **Poses**: `scripts/make_poses.py` (relaxed: arms down, weight on the right leg; action: holding a small quad frame, prop
  `drone_frame.fbx`) -> one-pose FBX anims. In Unreal set the anim's retarget source to the character's own body mesh, or
  MetaHuman's scaled translation retargeting grows him ~15%.
- Unreal: `scripts/ue_sheet_v2.py` (imports + scenes + MRQ), sheets: `scripts/make_sheets_v2.py`.
  Rebuild B: `blender -b --python scripts/make_hair.py -- B`, `blender -b --python scripts/fit_garments.py -- B`,
  `blender -b --python scripts/make_poses.py -- B`, `python scripts/run_ue.py scripts/ue_safe.py INV_SCRIPT=<abs>/scripts/ue_sheet_v2.py INV_ID=B`,
  `python scripts/make_sheets_v2.py`. (C: same without make_hair; `POSES=relaxed` for make_poses.)

## Known weak spots (second pass)
See the final report in the handoff; kept here too: neckline is a wide tee neck with torn-looking bits at the
shoulders (needs a real crew-neck rib); sweatshirt reads thin (a tee shape, no hem/cuff ribbing); A-pose only;
skinned garment import into Unreal fails ("cannot merge bone tree with the existing skeleton" - the exported FBX has an
extra root node); hair is stock MetaHuman grooms (only C's afro truly reads wild).

## v4 (Sun 11/29 evening): his partner's design round - him younger/shorter/rounder + her (Lead_W)
Brief: `../PLAN.md` "his partner's design round". v3 stays as the backup (`/Game/MetaHumansSM6/Inventor_B`, `assets/B/`); v4 is new.
- **Him = `B4`** (`/Game/MetaHumansSM6/Inventor_B4`, `assets/B4/`): Bruce preset again, same skin/hair/beard/outfit options as B,
  plus (options.json `B4`): `body` = MetaHuman parametric body constraints (Height 169, Fat 1.0, Muscularity 0.15, Chest 107,
  Waist 113, Bicep 43 ...: a belly more than a chest), `face_blend` = face-model coefficients blended 75% toward the
  Orlando preset (younger, fuller, less sag), `face_tex` 85 (Orlando's younger skin detail). Head height ~170 cm.
- **Her = `W1` `W2` `W3`** (`/Game/MetaHumansSM6/Lead_W1..3`, settings `../woman/scripts/options.json`, files `../woman/assets/<id>/`):
  same scripts with `INV_HERE=<characters/woman>`. Presets Jelena / Etta / Sunita; Height 184 (head ~182 cm), Fat -0.9;
  small landmark sculpt (narrower jaw, crisper chin) for the angular face. Hair = stock groom (`WI_Hair_S_Updo` bun, or
  `WI_Hair_M_SideSweptFringe` for half-down) kept on (`keep_stock_hair`) + our own strands from `../woman/scripts/make_extras.py`
  (side-swept bangs, loose face-framing strands, a messy crown knot for half-up) and `head_props.fbx` (thin dark glasses,
  small silver hoops), placed by the pose's head delta like the wild groom.
- New/changed script knobs (all optional, old options unchanged): `ue_build.py` body / face_blend / landmarks / face_tex /
  mh_name; `ue_sheet_v2.py` keep_stock_hair, head props, `INV_CAM_H` (one fixed camera for the pair sheet), `INV_PREFIX`,
  always saves the groom + dirty packages before MRQ (a dirty groom stopped the render at a Save Content dialog);
  `fit_garments.py` `garment_subd` 2 (a round chest poked through the coarse shirt between vertices), `fill_hollows`
  (fit target with the torso hollows filled, outward only, so the sweatshirt bridges the chest/belly creases), jeans
  "black", neck-band face removal limited to the neck; `fit_ribs.py` bridge/chest passes, `final_off`, `yoke_drop`,
  `cut_front`, `yoke_keep_rows`.
- Sheets: `../woman/scripts/make_sheets_v4.py` -> `../woman/lead-W-options.png`, `../woman/pair-v4.png`, `inventor-B-v4.png`.
- Rebuild one: `python scripts/run_ue.py scripts/ue_safe.py INV_SCRIPT=<abs>/scripts/ue_build.py INV_ID=W1 INV_HERE=<abs>/../woman`,
  `INV_HERE=... blender -b --python scripts/fit_garments.py -- W1`, `POSES=relaxed INV_HERE=... blender -b --python scripts/make_poses.py -- W1`,
  `blender -b --python ../woman/scripts/make_extras.py -- W1` (Blender 5.1 sometimes crashes in the hair-curve writes: rerun),
  `... ue_sheet_v2.py INV_ID=W1 INV_HERE=...`, pair: `... INV_JOBS=relaxed:front INV_CAM_H=190 INV_PREFIX=pair_ INV_IMPORT=0`.
- Known weak spots (v4): his sweatshirt still shows a soft chest shelf under the yoke edge (the shirt follows the round
  chest; garment_subd 2 + final_off stop the skin poking through, fill_hollows only softens the belly crease); a small light
  pocket patch at his right hip; her sweater shoulders read a little boxy (male long-sleeve template), small light slivers at
  the collar / cuffs; option 3's crown knot is subtle; skin-detail texture index for "younger" is a guess (Orlando's 85).

## v4b (Sun 11/29 night): fix round for him + Lead_W option 3 (his partner's pick)
Pictures: `inventor-B-v4b.png`, `../woman/lead-W3-v2.png`, `../woman/pair-v4b.png` (`../woman/scripts/make_sheets_v4b.py`).
v4 renders kept in `assets/B4/renders_v4_orig/` and `../woman/assets/W3/renders_v4_orig/`, v4 garment files in `assets/<id>/backup_v4/`.
W1 / W2 untouched.
- **`scripts/fit_drape.py`** (exec'd at the end of `fit_ribs.py` when `drape_hull` is 1): the torso skin as a radius field round a
  vertical axis -> hull (convex in every slice, no dip down every vertical line) -> blur + fleece gap; every plain torso shirt
  vertex and the yoke over it are laid on that one surface. Removes the chest ledge / lip under the chest and the yoke-edge ridge.
  Knobs: `drape_amt` (<1 lets some body shape through), `drape_off`, `drape_min`, `drape_low` ("body": below the belly's fullest
  point follow the body; "waist": fitted - only bridge from the waist up, keep the waist and hips), `drape_hem_fade`,
  `drape_sleeve` (smooth the upper sleeves), `sleeve_fit` (sleeves onto the arm + this gap, for a fitted sweater),
  `yoke_blend` (yoke edge rows sink onto the shirt), `armpit_smooth`, `liner` (a thin knit copy of the body skin under the
  sweatshirt, same weights: any gap that opens in a pose shows knit, never skin; `liner_reach`, `liner_reach_torso`).
- `fit_garments.py`: `sock_tile` (where the sock sits in the shoe atlas; shoes01 = upper right, the old lower-right guess missed
  it -> the white sock in the action pose), more dbg views (chestside, chestq34, hip, shfront, shside).
- `make_poses.py`: `arm_out` / `forearm_out` (B4 0.24 / 0.13: his hand used to sit inside the hip - that was the "light patch
  at the right hip pocket", his fingers through the jeans), extra preview view q34r.
- `../woman/scripts/make_extras.py`: knot size knobs (`knot_off`, `knot_r`, `knot_rv`, `knot_h`, `knot_tuck`, `knot_back`) and
  `bang_out` (lays our side sweep over the stock fringe). W3 now has `bangs` on + a bigger, higher crown knot.
- Rebuild him: `blender -b --python scripts/fit_garments.py -- B4`, `blender -b --python scripts/make_poses.py -- B4`,
  `python scripts/run_ue.py scripts/ue_safe.py INV_SCRIPT=<abs>/scripts/ue_sheet_v2.py INV_ID=B4`, pair:
  `... INV_ID=B4 INV_JOBS=relaxed:front INV_CAM_H=190 INV_PREFIX=pair_ INV_IMPORT=0`. Her: same with `INV_HERE=<abs>/../woman`
  and `INV_ID=W3` (+ `blender -b --python ../woman/scripts/make_extras.py -- W3`, `POSES=relaxed` for make_poses). Then
  `python ../woman/scripts/make_sheets_v4b.py`.
