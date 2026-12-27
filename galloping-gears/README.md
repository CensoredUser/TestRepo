# Galloping gear fidget

A hand-held fidget for the Bambu Lab P1S. Two identical oval gears, each
turning off-center on its own 608 skate bearing, mesh all the way round.
Flick one and the pair lurches: each gear runs at between half and twice
the speed of the other, twice over in every turn. A flip lever drops a
pawl onto a click ring for a ratchet buzz, and a thumb ball rolls in the
grip.

![Preview](preview.png)

## What you need

- Four printed pieces, no supports: the frame (its lever and ball print
  in place inside it), two oval gears and the top link.
- Two 608 bearings (22 mm outside, 8 mm bore, 7 mm wide).

The toy is about 109 x 80 x 19 mm. It takes about 48 g of PLA and weighs
about 72 g with the bearings (estimates).

## Files

| File | What it is |
| --- | --- |
| `galloping_gears_P1S.3mf` | Bambu Studio project, three plates so each can be a different color |
| `galloping_gears_P1S_one_plate.3mf` | The same pieces and profiles on one plate, for one color |
| `frame_with_lever_and_ball.stl` | Frame with its lever and ball, as it prints (keep as one object) |
| `oval_gear.stl` | One gear, top face down; print two |
| `top_link.stl` | The link, flat top down |
| `source/` | Parametric source of the parts, the gear outline script and the print specs |

## Printing

Open either project in Bambu Studio. It selects the P1S with a 0.4 mm
nozzle, the Textured PEI plate and the profile **Galloping gears - PLA**.
For PETG, pick **Galloping gears - PETG** in both the filament slot and
the process dropdown. PLA is the better choice: it is stiffer, so the
clicks are crisper, and it is less likely to fuse the pieces that print
0.25 mm apart.

In the three-plate project, plate 1 holds the frame and link and plates
2 and 3 hold one gear each. Load a different color before each plate for
a three-color toy.

Changed from the stock 0.20 mm Standard profile:

| Setting | Value | Why |
| --- | --- | --- |
| Supports | off | Every piece is drawn to print without them |
| Brim | none | A brim would bridge the 0.25 mm gaps round the lever and ball |
| Wall loops | 6 | Stiff frame; solid lever, springs and posts |
| Wall generator | Arachne | Fills the 0.8 mm spring blades with no gap down the middle |
| Infill | 40% gyroid | A firm grip without much weight |
| Gear infill (per object) | 100% zig-zag | Heavy gears coast longer after a flick |
| Outer wall speed | 120 mm/s (100 for PETG) | Truer teeth, gaps and bearing seats |
| Precise wall | on | Keeps the tooth play and the 0.25 mm gaps to size |
| Scarf seam | on, external, conditional | Fewer seam bumps on the tooth flanks |
| Avoid crossing walls | on | Fewer strings across the gaps |
| PETG fan | max 60%, overhangs 90% | Layer bond in the springs, clean chamfers |

Check before printing:

- The frame lies flat with the ball's pit facing up. Don't rotate it,
  and don't split it into objects or parts.
- Each gear lies on its top face, the one with the two dots, with the
  round click ring up.
- The link lies on its flat top with the two pins up.
- Supports stay off, no brim is added, and layer height stays 0.20 mm.

## Putting it together

1. Let the print cool on the plate, then pop the pieces off.
2. Push the lever up from where it printed, one click, to its off place.
3. Roll the ball until it turns freely. Its underside prints rough.
4. Press a bearing into each gear from the side with the notched ring,
   up against the lip.
5. Press the gears onto the frame's posts so that the two dots meet on
   the line between the posts: the dot on one gear's narrow end against
   the dot on the other's wide end. Any other pairing will bind.
6. Press the link's pins into the bearings from above.

## Using it

- **Gallop:** hold the grip, lever off, and flick a gear. Held upright,
  the gears also swing to rest heavy side down.
- **Buzz:** flip the lever on and turn a gear with a finger, 20 clicks a
  turn. With the lever on a flick stops within about a turn.
- **Roll:** roll the ball with your thumb.

For a longer coast, clean the grease out of the bearings.

## Tuning

- Teeth bind: check the dots first. Then dry the filament, or set X-Y
  contour compensation to -0.05 mm. The teeth are drawn with 0.6 mm of
  backlash and should still run if every surface prints 0.1 mm proud.
- Bearing loose or too tight in a gear: change "Leaf squeeze on the
  bearing" (0.3 mm) in `source/gear_a.part.txt` and `gear_b.part.txt`.
- Buzz too soft or too stiff: change "Nub press on the click ring"
  (0.6 mm) in `source/pawl.part.txt`.
- Lever or ball fused: raise Elephant foot compensation to 0.20-0.25 mm.

## Status

This version has not been printed yet. The gear mesh was checked by
calculation at 720 positions round a turn (no overlap, 1.2 to 2.5
degrees of play). Coast time, click force, press fits and strength are
estimates from sums, stress tests and a simulation.

The teeth can pinch a fingertip where they meet: pads on the frame and
link are meant to cover that place from below and above, but it is open
from the sides. It has small parts, so it is not for small children. The
springs stay bent and may soften over months. PLA softens in a hot car.
Have someone qualified check the design before it is used.
