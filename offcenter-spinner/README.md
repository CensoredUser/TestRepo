# Off-center spinner fidget

A three-in-one fidget for the Bambu Lab P1S: it spins, it clicks and it
has a ball to roll. The spin runs on one 608 skate bearing that sits
8 mm off the disc's center, so the body swings round your fingers like a
cam and tugs them once a turn.

![Preview](preview.png)

## What you need

- The printed parts: one body (72 mm x 12 mm, with two click wheels and
  a ball printed in place inside it) and two finger caps. No supports.
- One 608 bearing (22 mm outside, 8 mm bore, 7 mm wide).

## Files

| File | What it is |
| --- | --- |
| `offcenter_spinner_P1S.3mf` | Bambu Studio project with tuned profiles embedded |
| `spinner_body.stl` | Body with its wheels and ball, as it prints (keep as one object) |
| `finger_cap.stl` | One finger cap; print two |
| `source/` | Parametric source of the parts and the print spec |

## Printing

Open `offcenter_spinner_P1S.3mf` in Bambu Studio. It selects the P1S
with a 0.4 mm nozzle, the Textured PEI plate and the profile
**Off-center spinner - PLA**. For PETG, pick **Off-center spinner - PETG**
in both the filament slot and the process dropdown. PLA is the better
choice here: the pieces stand only 0.25 mm apart, and PETG is more
likely to fuse them.

Changed from the stock 0.20 mm Standard profile:

| Setting | Value | Why |
| --- | --- | --- |
| Supports | off | Only the ball's underside is steeper than 45 degrees, and it is left rough on purpose |
| Brim | none | A brim would bridge the 0.25 mm gaps |
| Wall loops | 6 | A heavy rim for the spin; solid springs and bearing leaves |
| Wall generator | Arachne | Fills the 0.8 mm click springs with no gap down the middle |
| Infill | 40% gyroid | Weight for a longer spin |
| Outer wall speed | 120 mm/s (100 for PETG) | Truer gaps, teeth and bearing seat |
| Precise wall | on | Keeps the 0.25 mm gaps to size |
| Scarf seam | on, external, conditional | Fewer seam bumps on the wheels and ball |
| Avoid crossing walls | on | Fewer strings across the gaps |
| PETG fan | max 60%, overhangs 90% | Layer bond in the springs, clean chamfers |

Check before printing:

- The body lies flat with the spring slots and dimples facing up. Don't
  rotate it, and don't split it into objects or parts.
- The caps stand on their wide finger faces with the pins up.
- Supports stay off, and no brim is added.
- Layer height stays at 0.20 mm.

## Putting it together

1. Let the print cool on the plate, then pop the parts off.
2. Turn each wheel a full turn. The first click lifts the spring's tooth
   out of the pocket it printed in, so it may be stiff.
3. Roll the ball until it turns freely. Its underside prints rough and
   it has a flat where it stood on the bed.
4. Press the 608 bearing into the pocket from the top face until it
   sits on its ledge. Four sprung leaves grip it.
5. Press one cap into each side of the bearing's bore.

To take the bearing out again, pull the caps off and push its outer
ring up from below.

## Using it

- **Spin:** pinch the caps between thumb and middle finger and flick the
  rim. Held level it swings round off-center; held upright it also rocks
  like a pendulum as it slows.
- **Click:** hold the body and roll either wheel at the rim with your
  thumb, 12 clicks a turn.
- **Roll:** hold the body and roll the ball with your thumb.

For a longer spin, clean the grease out of the bearing.

## Tuning

- Clicks too soft: raise "Click spring thickness" in `source/body.part.txt`
  from 0.8 to 1.0 mm, which roughly doubles the force.
- Pieces fused: dry the filament, raise Elephant foot compensation to
  0.20-0.25 mm, then set X-Y contour compensation to -0.05 mm and
  X-Y hole compensation to +0.05 mm.
- Bearing loose or too tight: change "Leaf squeeze on the bearing"
  (0.3 mm) in the same file.

## Status

This version has not been printed yet. Coast time, click force and the
bearing's grip are estimates from sums, stress tests and a simulation.

It has small parts and a swinging rim, so it is not for small children.
PLA softens in a hot car. Have someone qualified check the design
before it is used.
