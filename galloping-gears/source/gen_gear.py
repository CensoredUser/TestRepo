import math, numpy as np
from gear import gear_outline, PERIM, A_SEMI, ECC

N, ADD, DED, PA, BL = 17, 2.0, 2.45, 25, 0.6
full, m, pitch, tipw = gear_outline(N, ADD, DED, math.radians(PA), BL)
inset, _, _, _ = gear_outline(N, ADD, DED, math.radians(PA), BL, inset=0.5)
assert len(full) == len(inset)

def pts(poly):
    return '[' + ', '.join('[%.3f mm, %.3f mm]' % (x, y) for x, y in poly) + ']'

TEMPLATE = '''partdown 3
part "%(name)s" {
  material "PLA"
  color "%(color)s"
  // why: printed solid, so the gear is as heavy as plastic allows and a flick lasts longer
  made by print(walls: 4, infill: 100)
  or made by print(walls: 4, infill: 100), material "PETG"

  // An elliptical gear that turns about one focus of its pitch ellipse. Two of these, with their axes one major axis apart,
  // roll on each other all the way round while their speed ratio swings from 1:2 to 2:1.
  // The outline is worked out by gen_gear.py: %(n)d teeth, evenly spaced along the ellipse and set square to it,
  // one tooth centered on the vertex nearest the axis (+x) and so a gap on the far vertex.
  // Semi-major axis %(a).1f mm, eccentricity 1/3, axis %(c).1f mm from the ellipse's middle.
  // Tooth: module %(m).3f mm, %(pa)d degree pressure angle, %(add).2f mm above and %(ded).2f mm below the pitch ellipse, each flank %(half_bl).2f mm thin for backlash.
  // why: with that much backlash the teeth still run free if every surface prints 0.1 mm proud; drawn, gear B has 1.2 to 2.5 degrees of play
  let semi_major = %(a).3f mm
  let focus = %(c).3f mm
  let axes_apart = 2 * semi_major
  let teeth = %(n)d
  let outline = %(full)s
  // the same outline with the teeth 0.5 mm slimmer and shorter, for a bevel on both faces
  let outline_in = %(inset)s

  let hub_h = 3 mm
  let plate_h = 9 mm
  let height = hub_h + plate_h
  let bevel = 0.5 mm

  // The 608 bearing: pushed in from below, up against a lip under the top face
  let bearing_r = 11 mm
  let bearing_w = 7 mm
  // why: the bearing's top stands 1 mm under the gear's top face, where the lip covers its outer ring
  let lip = 1 mm
  let bearing_z = height - lip - bearing_w
  let pocket_r = bearing_r + 0.15 mm
  let open_r = 9.8 mm
  // why: three sprung leaves on the wide side squeeze the bearing against the solid wall on the narrow side, so a loose or a tight printer still holds it
  param grip = 0.3 mm in 0.15..0.45 mm "Leaf squeeze on the bearing"
  let leaf = 1.2 mm
  let leaf_slot = 1.4 mm
  let leaf_out = pocket_r + leaf
  let slot_out = leaf_out + leaf_slot
  let leaf_h = 4 mm
  let leaf_half = 26.5 deg
  let fan = formula(a, b, is: polygon([[0, 0], [40 mm * cos(a), 40 mm * sin(a)], [40 mm * cos((a + b) / 2), 40 mm * sin((a + b) / 2)], [40 mm * cos(b), 40 mm * sin(b)]]))
  let bay_ring = formula(r_out, is: (circle(r: r_out) - circle(r: 9 mm)) & fan(-leaf_half, leaf_half))

  // The click ring under the gear: a round hub about the axis with shallow notches, which the frame's pawl rattles over
  param hub_r = 12.9 mm in 12.6..13 mm "Click ring radius"
  param notches: count = 20 in 16..24 "Clicks in a turn"
  param notch = 0.35 mm in 0.25..0.45 mm "Click depth"
  // why: the notches are wider than the pawl's nub, so the nub climbs out on a gentle slope and the ring buzzes instead of locking
  let notch_r = 1.6 mm

  // The toothed plate, with a bevel round both faces so that the teeth have no sharp edge
  sketch low_in on xy(hub_h) { rim = polygon(outline_in) }
  sketch low on xy(hub_h + bevel) { rim = polygon(outline) }
  sketch high on xy(height - bevel) { rim = polygon(outline) }
  sketch high_in on xy(height) { rim = polygon(outline_in) }
  bevel_low = loft([low_in, low])
  plate = extrude(low, plate_h - 2 * bevel)
  bevel_high = loft([high, high_in])

  sketch hub_plan on xy {
    ring = circle(r: hub_r) - spin(circle(r: notch_r, center: [hub_r + notch_r - notch, 0]), count: notches)
  }
  hub = extrude(hub_plan, hub_h + 0.1 mm)

  // The bearing pocket, open below, with the lip above it
  sketch pocket_section on xz {
    half = polygon([[0, -1 mm], [pocket_r + 0.6 mm, -1 mm], [pocket_r + 0.6 mm, 0], [pocket_r, 0.6 mm], [pocket_r, bearing_z + bearing_w], [open_r, bearing_z + bearing_w], [open_r, height - 0.4 mm], [open_r + 0.4 mm, height], [open_r + 0.4 mm, height + 1 mm], [0, height + 1 mm]])
  }
  pocket = cut(pocket_section, axis: y)

  // A bay behind each leaf, open at the top face. Below the leaves its wall closes in again in 45 degree steps, so that it prints without supports when the gear lies top face down.
  sketch bay_plan on xy(height) {
    one = bay_ring(slot_out)
    all = turn(one, 110 deg) + turn(one, 180 deg) + turn(one, 250 deg)
  }
  bay = cut(bay_plan, depth: height - hub_h - 2.4 mm)
  sketch step_1 on xy(hub_h + 2.4 mm) {
    one = bay_ring(slot_out - 0.4 mm)
    all = turn(one, 110 deg) + turn(one, 180 deg) + turn(one, 250 deg)
  }
  close_1 = cut(step_1, depth: 0.4 mm)
  sketch step_2 on xy(hub_h + 2 mm) {
    one = bay_ring(slot_out - 0.8 mm)
    all = turn(one, 110 deg) + turn(one, 180 deg) + turn(one, 250 deg)
  }
  close_2 = cut(step_2, depth: 0.4 mm)
  sketch step_3 on xy(hub_h + 1.6 mm) {
    one = bay_ring(slot_out - 1.2 mm)
    all = turn(one, 110 deg) + turn(one, 180 deg) + turn(one, 250 deg)
  }
  close_3 = cut(step_3, depth: 0.4 mm)
  sketch step_4 on xy(hub_h + 1.2 mm) {
    one = bay_ring(slot_out - 1.6 mm)
    all = turn(one, 110 deg) + turn(one, 180 deg) + turn(one, 250 deg)
  }
  close_4 = cut(step_4, depth: 0.4 mm)
  sketch step_5 on xy(hub_h + 0.8 mm) {
    one = bay_ring(slot_out - 2 mm)
    all = turn(one, 110 deg) + turn(one, 180 deg) + turn(one, 250 deg)
  }
  close_5 = cut(step_5, depth: 0.4 mm)
  sketch step_6 on xy(hub_h + 0.4 mm) {
    one = bay_ring(slot_out - 2.4 mm)
    all = turn(one, 110 deg) + turn(one, 180 deg) + turn(one, 250 deg)
  }
  close_6 = cut(step_6, depth: 0.4 mm)

  // The leaves: each joins the bay's wall at one end and is free at the other, with a pad near the free end that presses on the bearing
  sketch leaf_plan on xy(height - leaf_h) {
    one = ((circle(r: leaf_out) - circle(r: pocket_r)) & fan(-leaf_half - 3 deg, leaf_half - 3 deg)) + ((circle(r: leaf_out - 0.1 mm) - circle(r: bearing_r - grip)) & fan(leaf_half - 14 deg, leaf_half - 6 deg))
    all = turn(one, 110 deg) + turn(one, 180 deg) + turn(one, 250 deg)
  }
  leaves = extrude(leaf_plan, leaf_h)

  // A lead-in under the pads, for the bearing coming up from below
  sketch pad_section on xz {
    half = polygon([[0, height - leaf_h - 0.1 mm], [bearing_r + 0.1 mm, height - leaf_h - 0.1 mm], [bearing_r - grip - 0.15 mm, height - leaf_h + 0.7 mm], [0, height - leaf_h + 0.7 mm]])
  }
  pad_lead = cut(pad_section, axis: y)

  // Ripples on the top face: three arcs about the axis, each shorter than the last, that spread toward the wide end. They show how far off center the gear turns, and point at the gap on the wide end.
  let ripple = 1.3 mm
  let arc = formula(r, half, is: ((circle(r: r + ripple / 2) - circle(r: r - ripple / 2)) & fan(180 deg - half, 180 deg + half)) + circle(d: ripple, center: [r * cos(180 deg - half), r * sin(180 deg - half)]) + circle(d: ripple, center: [r * cos(180 deg + half), r * sin(180 deg + half)]))
  sketch ripple_plan on xy(height) {
    all = arc(17.6 mm, 72 deg) + arc(20.9 mm, 50 deg) + arc(24.2 mm, 24 deg)
  }
  ripples = cut(ripple_plan, depth: 0.5 mm)

  // Timing mark: on assembly the dotted tooth on one gear's narrow end goes into the gap that the other gear's ripples point at
  near_dot = hole(bevel_high.top, at: [%(near_dot).2f mm, 0], d: 1.4 mm, depth: 0.5 mm)

  frame print_bed = place(bevel_high.top, at: [0, 0])
  frame axis = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}
'''
a = A_SEMI; c = a*ECC
vals = dict(n=N, a=a, c=c, m=m, pa=PA, add=ADD, ded=DED, half_bl=BL/4, full=pts(full), inset=pts(inset),
            near_dot=a-c+0.2)
import sys
out = sys.argv[1]
for fn, name, color in (('gear_a.part.txt', 'Gear A', '#efe6d2'), ('gear_b.part.txt', 'Gear B', '#f26a1b')):
    v = dict(vals, name=name, color=color)
    open(out+'/'+fn, 'w').write(TEMPLATE % v)
print('wrote gears: module %.3f pitch %.3f points %d tip %.2f' % (m, pitch, len(full), tipw))
