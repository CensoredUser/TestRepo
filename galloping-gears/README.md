# Galloping gear fidget

A hand-held fidget for the Bambu Lab P1S. Two identical oval gears, each
turning off-center on its own 608 skate bearing, mesh all the way round.
Flick one and the pair lurches: each gear runs at between half and twice
the speed of the other, twice over in every turn. The gears ride on a
flat graphite pebble. Two flush thumb levers, one per gear, each drop a
hidden pawl onto a click ring for a ratchet buzz, and a thumb ball rolls
in a collar between them.

![Preview](preview.png)

## What you need

- Four printed pieces, no supports: the body (its two levers and the
  ball print in place inside it), two oval gears and the top bridge.
- Two 608 bearings (22 mm outside, 8 mm bore, 7 mm wide).

The toy is about 110 x 89 x 20 mm. It takes about 73 g of PLA and weighs
about 96 g with the bearings (estimates).

## Files

| File | What it is |
| --- | --- |
| `galloping_gears_P1S.3mf` | Bambu Studio project, three plates: graphite body and bridge, a bone-white gear, an orange gear |
| `galloping_gears_P1S_one_plate.3mf` | The same pieces and profiles on one plate, for one color |
| `body_with_levers_and_ball.stl` | Body with its levers and ball, as it prints (keep as one object) |
| `oval_gear.stl` | One gear, rippled top face down; print two |
| `top_bridge.stl` | The bridge, flat top down |
| `source/` | Parametric source of the parts, the gear outline script and the print specs |

## Printing

Open either project in Bambu Studio. It selects the P1S with a 0.4 mm
nozzle, the Textured PEI plate and the profile **Galloping gears - PLA**.
PLA is the better choice: it is stiffer, so the clicks are crisper, and
it is less likely to fuse the pieces that print 0.25 mm apart.

In the three-plate project, plate 1 (body and bridge) uses filament 1,
plate 2 (one gear) uses filament 2 and plate 3 (the other gear) uses
filament 3. Without an AMS, load the color for a plate and print that
plate alone; any three colors work. The one-plate project uses one
filament for everything.

For PETG, pick **Galloping gears - PETG** in the process dropdown and in
every filament slot that you use.

Changed from the stock 0.20 mm Standard profile:

| Setting | Value | Why |
| --- | --- | --- |
| Supports | off | Every piece is drawn to print without them |
| Brim | none | A brim would bridge the 0.25 mm gaps round the levers and ball |
| Wall loops | 6 | Stiff body; solid levers, springs and posts |
| Wall generator | Arachne | Fills the 0.8 mm pawl blades with no gap down the middle |
| Infill | 40% gyroid | A firm body without much weight |
| Gear infill (per object) | 100% zig-zag | Heavy gears coast longer after a flick |
| Outer wall speed | 120 mm/s (100 for PETG) | Truer teeth, gaps and bearing seats |
| Precise wall | on | Keeps the tooth play and the 0.25 mm gaps to size |
| Scarf seam | on, external, conditional | Fewer seam bumps on the tooth flanks |
| Avoid crossing walls | on | Fewer strings across the gaps |
| PETG fan | max 60%, overhangs 90% | Layer bond in the springs, clean chamfers |

Check before printing:

- The body lies flat with the ball's collar and the two posts up. Don't
  rotate it, and don't split it into objects or parts.
- Each gear lies on its rippled face, with the round click ring up.
- The bridge lies on its flat top with the two pins up.
- Supports stay off, no brim is added, and layer height stays 0.20 mm.

## Putting it together

1. Let the print cool on the plate, then pop the pieces off.
2. Free each lever: push its ribbed pad away from the ball, toward the
   body's edge, until it clicks once. That is off. One more click the
   same way is on; push it back toward the ball for off.
3. Roll the ball until it turns freely. Its underside prints rough.
4. Press a bearing into each gear from the side with the notched ring,
   up against the lip.
5. Press the gears onto the body's posts, rippled faces up, so that the
   dotted tooth on one gear's narrow end sits in the gap that the other
   gear's ripples point at. Any other pairing will bind.
6. Press the bridge's pins into the bearings from above.

## Using it

- **Gallop:** hold the body, both levers off, and flick a gear. Held
  upright, the gears also swing to rest heavy side down.
- **Buzz:** click a lever on and turn a gear with a finger, 20 clicks a
  turn. With both on, each ring clicks at its own gear's changing
  speed, the drag doubles, and a flick stops within about a turn.
- **Roll:** roll the ball with your thumb.

For a longer coast, clean the grease out of the bearings.

## Tuning

- Teeth bind: check the timing dot first. Then dry the filament, or set
  X-Y contour compensation to -0.05 mm. The teeth are drawn with 0.6 mm
  of backlash and should still run if every surface prints 0.1 mm proud.
- A gear rubs the body: the teeth pass 1.2 mm over it, so look for a
  bearing that is not pressed home or a gear that printed warped.
- Bearing loose or too tight in a gear: change "Leaf squeeze on the
  bearing" (0.3 mm) in `source/gear_a.part.txt` and `gear_b.part.txt`.
- Buzz too soft or too stiff: change "Nub press on the click ring"
  (0.6 mm) in `source/pawl.part.txt`.
- Lever click too soft or too stiff: change "Click leaf thickness"
  (1.2 mm) in `source/frame.part.txt`.
- Levers or ball fused: raise Elephant foot compensation to
  0.20-0.25 mm, or raise "Gap between pieces" (0.25 mm) in
  `source/frame.part.txt`.

## Status

This version has not been printed yet. The gear mesh was checked by
calculation at 720 positions round a turn (no overlap, 1.2 to 2.5
degrees of play). Coast time, click force, press fits and strength are
estimates from sums, stress tests and a simulation. The simulation left
the body out of its contacts, so it does not show whether a gear that
runs out of true would rub the body.

The levers' in-place gaps and rim ridges are untried: the levers could
fuse or sit loose, and they have about 0.3 mm of up-and-down play, so
they may tick. With a lever on, a narrow see-through slot shows beside
its pad.

The teeth can pinch a fingertip where they meet: the body below and the
bridge's waist above are meant to cover that place, but it is open from
the sides. A fingertip can also be nipped where a lever's end closes on
its ramp. It has small parts, so it is not for small children. The
springs stay bent and may soften over months. PLA softens in a hot car.
Have someone qualified check the design before it is used.
