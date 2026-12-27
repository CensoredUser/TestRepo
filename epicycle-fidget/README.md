# Epicycle fidget

A print-in-place click fidget for the Bambu Lab P1S. It prints flat as one
64 mm x 10 mm puck of three captive pieces, with no supports and no assembly.

![Preview](preview.png)

## How it works

- **Hub** (small disc): pinch it between thumb and middle finger, fingertips
  in the two seats round its center hole.
- **Middle disc**: carries the hub off-center, plus three spring arms.
- **Grip ring**: stroke its scalloped rim with a fingertip.

Each joint is a one-way soft ratchet, and the two are of opposite hand:

- Stroke the rim **clockwise** (seen from the top face) and the ring and middle
  disc swing round the hub together, off-center, with 12 slow clicks a turn.
- Stroke it **counter-clockwise** and the ring spins alone, with 24 quick
  clicks a turn.

## Files

| File | What it is |
| --- | --- |
| `epicycle_fidget_P1S.3mf` | Bambu Studio project with tuned profiles embedded |
| `epicycle_fidget.stl` | The same model for other slicers (print as placed) |
| `source/` | Parametric source of the three parts and the print spec |

## Printing

Open `epicycle_fidget_P1S.3mf` in Bambu Studio. It selects the P1S with a
0.4 mm nozzle, the Textured PEI plate and the profile **Epicycle fidget - PLA**.
For PETG, pick **Epicycle fidget - PETG** in both the filament slot and the
process dropdown.

Changed from the stock 0.20 mm Standard profile:

| Setting | Value | Why |
| --- | --- | --- |
| Supports | off | Every underside is a 45 degree chamfer or steeper |
| Brim | none | A brim would bridge the 0.4 mm gaps between the pieces |
| Wall loops | 4 | The 1.0 and 1.4 mm spring arms print as solid walls |
| Wall generator | Arachne | Fills thin arms with no gap down the middle |
| Infill | 35% gyroid | Heft in the hand and a fuller click sound |
| Outer wall speed | 120 mm/s (100 for PETG) | Truer rims and teeth |
| Precise wall | on | Keeps the 0.4 mm gaps to size |
| Scarf seam | on, external, conditional | Fewer seam bumps on the rubbing rims |
| Avoid crossing walls | on | Fewer strings across the gaps |
| PETG fan | max 60%, overhangs 90% | Layer bond in the springs, clean chamfers |

Check before printing:

- The puck lies flat with the spring slots facing up, as loaded. Don't
  rotate it, and don't split it into objects or parts.
- Supports stay off, and no brim is added.
- Layer height stays at 0.20 mm: the model's steps are multiples of it.

## First use

Let it cool on the plate, then pop it off. Turn each joint the easy way
first. The first few clicks may be stiff while stray strings break.

If the pieces are fused, try in this order: dry the filament, raise
Elephant foot compensation to 0.20-0.25 mm, then set X-Y contour
compensation to -0.05 mm and X-Y hole compensation to +0.05 mm.

## Status

This design has not been printed yet. Click force, sound and fit are
estimates from sums, stress tests and a rough simulation, so a first print
may show that the gaps or teeth need tuning.

It is not for small children: a broken spring arm would be a small part.
PLA softens in a hot car. Have someone qualified check the design before
it is used.
