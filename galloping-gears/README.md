# Galloping gear fidget

A hand-held fidget for the Bambu Lab P1S. Two flat oval bar spinners
with gear teeth round their rims mesh all the way round. Each turns
about its own middle on a 608 skate bearing and carries a 608 in each
end as a weight, three bearings in a row, like a bar spinner. Flick one
and the pair gallops: each runs at between about half and twice the
speed of the other, twice over in every turn. The spinners overhang a
small flat graphite body. On its lower end, a thumb ball rolls in a
collar between two flush dials, one per spinner, that each switch a
ratchet buzz on and off.

![Preview](preview.png)

## What you need

- Five printed pieces, no supports: the body (its two dials and the
  ball print in place inside it), two rotors and two axle caps.
- Six 608 bearings (22 mm outside, 8 mm bore, 7 mm wide).

The toy is about 133 x 111 x 19 mm as it rests, and about 153 mm across
at its widest while it turns. It takes about 83 g of PLA and weighs
about 155 g with the bearings (estimates).

## Files

| File | What it is |
| --- | --- |
| `galloping_gears_P1S.3mf` | Bambu Studio project, three plates: graphite body and caps, a bone-white rotor, an orange rotor |
| `galloping_gears_P1S_one_plate.3mf` | The same pieces and profiles on one plate, for one color |
| `body_with_dials_and_ball.stl` | Body with its dials and ball, as it prints (keep as one object) |
| `bar_spinner_rotor.stl` | One rotor, top face down; print two |
| `axle_cap.stl` | One cap, flat top down; print two |
| `source/` | Parametric source of the parts, the rotor outline script and the print specs |

## Printing

Open either project in Bambu Studio. It selects the P1S with a 0.4 mm
nozzle, the Textured PEI plate and the profile **Galloping gears - PLA**.
PLA is the better choice: it is stiffer, so the clicks are crisper, and
it is less likely to fuse the pieces that print 0.25 mm apart.

In the three-plate project, plate 1 (body and caps) uses filament 1,
plate 2 (one rotor) uses filament 2 and plate 3 (the other rotor) uses
filament 3. Without an AMS, load the color for a plate and print that
plate alone; any three colors work. The one-plate project uses one
filament for everything.

For PETG, pick **Galloping gears - PETG** in the process dropdown and in
every filament slot that you use.

Changed from the stock 0.20 mm Standard profile:

| Setting | Value | Why |
| --- | --- | --- |
| Supports | off | Every piece is drawn to print without them |
| Brim | none | A brim would bridge the 0.25 mm gaps round the dials and ball |
| Wall loops | 6 | Stiff body; solid dials, springs and posts |
| Wall generator | Arachne | Fills the thin spring leaves with no gap down the middle |
| Infill | 40% gyroid | A firm body without much weight |
| Rotor infill (per object) | 100% zig-zag | Solid teeth and bearing walls, and a heavier rotor coasts longer |
| Outer wall speed | 120 mm/s (100 for PETG) | Truer teeth, gaps and bearing seats |
| Precise wall | on | Keeps the tooth play and the 0.25 mm gaps to size |
| Scarf seam | on, external, conditional | Fewer seam bumps on the tooth flanks |
| Avoid crossing walls | on | Fewer strings across the gaps |
| PETG fan | max 60%, overhangs 90% | Layer bond in the springs, clean chamfers |

Check before printing:

- The body lies flat with the ball's collar and the two posts up. Don't
  rotate it, and don't split it into objects or parts.
- Each rotor lies on its top face (the one with four small dots), with
  the round notched ring up.
- Each cap lies on its flat top with the pin up.
- Supports stay off, no brim is added, and layer height stays 0.20 mm.
- In the preview, the body's top skin bridges over the hidden dial
  works about 4.4 mm up, across as much as 26 mm. If those bridges sag
  on your printer, slow the bridge speed.

## Putting it together

1. Let the print cool on the plate, then pop the pieces off.
2. Free each dial: turn its bar toward the line mark beside it until it
   clicks once. That is on, and the dial does not go back past it. A
   further click toward the ring mark is off.
3. Roll the ball until it turns freely. Its underside prints rough.
4. Press three bearings into each rotor from the side with the notched
   ring: one in the middle and one in each end, up against the lip.
   Each end bearing should snap past a small ridge. Check that none of
   them drops out when you shake the rotor.
5. Press the rotors onto the body's posts, dotted faces up, with one
   rotor pointing at the other and the other across it, so that a
   dotted tip tooth of the first sits in a dotted gap at the second's
   waist. Any other pairing will bind.
6. Press a cap's pin into each middle bearing from above. The caps keep
   the rotors from lifting off.

## Using it

- **Gallop:** hold the lower end of the body, both dials off, and flick
  a rotor.
- **Buzz:** turn a dial on and turn a rotor with a finger, 20 clicks a
  turn. With both on, each ring clicks at its own rotor's changing
  speed. Switch the dials while the rotors are at rest: the tooth tips
  pass about 1 mm from the end of each dial's bar.
- **Roll:** roll the ball with your thumb.

For a longer coast, clean the grease out of the two middle bearings.

## Tuning

- Teeth bind: check the timing dots first. Then dry the filament, or set
  X-Y contour compensation to -0.05 mm. The teeth are drawn with 0.6 mm
  of backlash and should still run if every surface prints 0.1 mm proud.
- A rotor rubs the body: the teeth pass 1.2 mm over it, so look for a
  bearing that is not pressed home or a rotor that printed warped.
- Bearing loose or too tight in a rotor: change "Leaf squeeze on the
  bearing" (0.3 mm) in `source/gear_a.part.txt` and `gear_b.part.txt`.
- Buzz too soft or too stiff: change "Nub press on the click ring"
  (0.6 mm) in `source/frame.part.txt`.
- Dial click too soft or too stiff: change "Click leaf thickness"
  (1.3 mm) in `source/frame.part.txt`.
- Dials or ball fused: raise Elephant foot compensation to
  0.20-0.25 mm, or raise "Gap between pieces" (0.25 mm) in
  `source/frame.part.txt`.
- A different tooth count or oval: edit the numbers at the top of
  `source/gen_rotor.py`, which writes the rotor outline.

## Status

This version has not been printed yet. The gear mesh was checked by
calculation at 720 positions round a turn (no overlap, 0.8 to 1.6
degrees of play). Coast time, click force, press fits and strength are
estimates from sums, stress tests and a simulation. A stress estimate of
a dial forced against its stop was too rough to count as a pass. A rotor
stopped dead from a fast spin passed only narrowly, and only with the
load spread over two tooth flanks.

The dials' hidden works and the long bridges over them are untried: a
dial could fuse or sit loose, and its click is light. Each end bearing
is held only by a lip above, two sprung leaves and a small ridge. A drop
or a knock could free one; the rotor would then be far out of balance.
The backlash should clack as the drive changes sides, four times a turn.

The teeth draw skin in where they mesh, and the rotors are heavy enough
to pinch hard. Their tips sweep 1.2 mm above the body and cross its
edges, so fingers on the upper part of the body or under the rotors are
in their path. Keep hair, cords and loose sleeves away from the teeth.
It has small parts, so it is not for small children. The springs stay
bent and may soften over months. PLA softens in a hot car. Have someone
qualified check the design before it is used.
