import math, sys, numpy as np
from oval import Oval, outline

A, E, N, PA, BL = 42.0, 0.3, 26, 25, 0.6
ov = Oval(A, E)
pitch = ov.PERIM/N; m = pitch/math.pi
ADD, DED = round(0.78*m, 2), round(0.95*m, 2)
full, m, pitch, tipw = outline(ov, N, ADD, DED, math.radians(PA), BL)
inset, _, _, _ = outline(ov, N, ADD, DED, math.radians(PA), BL, inset=0.3)
assert len(full) == len(inset)
WX = 24.5

def pts(poly):
    return '[' + ', '.join('[%.3f mm, %.3f mm]' % (x, y) for x, y in poly) + ']'

# walls left round the pockets
def seg_dist(P, c):
    a = P; b = np.roll(P, -1, axis=0); d = b-a
    t = np.clip(((c-a)*d).sum(1)/(d*d).sum(1), 0, 1)
    return np.linalg.norm(a+t[:, None]*d-c, axis=1).min()
print('wall round an end pocket: %.2f mm, round the middle pocket: %.2f mm, tip radius %.2f, waist radius %.2f' % (
    seg_dist(full, np.array([WX, 0.0]))-11.15, seg_dist(full, np.array([0.0, 0.0]))-11.15, np.abs(full[:, 0]).max(), np.abs(full[:, 1]).max()))

TEMPLATE = '''partdown 3
part "%(name)s" {
  material "PLA"
  color "%(color)s"
  // why: printed solid, so the rotor is as heavy as plastic allows and a flick lasts longer
  made by print(walls: 4, infill: 100)
  or made by print(walls: 4, infill: 100), material "PETG"

  // A bar spinner with gear teeth round its rim. Its pitch curve is an oval that turns about its own middle, so it balances by its symmetry.
  // Two of these, one a quarter turn round from the other, roll on each other all the way round while their speed ratio swings between %(k1).2f and %(k2).2f, twice in each turn.
  // Three 608 bearings sit in a row: the one in the middle is the axle, and one in each end is a weight.
  // The outline is worked out by gen_rotor.py: %(n)d teeth, evenly spaced along the oval and set square to it, a tooth on each tip and so a gap on each side of the waist.
  // Long pitch radius %(a).2f mm, short pitch radius %(b).3f mm.
  // Tooth: module %(m).3f mm, %(pa)d degree pressure angle, %(add).2f mm above and %(ded).2f mm below the pitch oval, each flank %(half_bl).2f mm thin for backlash.
  // why: with that much backlash the teeth still run free if every surface prints 0.1 mm proud
  let long_r = %(a).3f mm
  let short_r = %(b).3f mm
  let axes_apart = long_r + short_r
  let tip_r = long_r + %(add).2f mm
  let teeth = %(n)d
  let outline = %(full)s
  // the same outline with the teeth 0.3 mm slimmer and shorter, for a bevel on both faces
  let outline_in = %(inset)s

  let hub_h = 3 mm
  // why: a bearing is 7 mm wide. A lip covers it above, and below it stands a little inside the underside, behind a ridge.
  let lip = 1 mm
  let sink = 1 mm
  let bearing_r = 11 mm
  let bearing_w = 7 mm
  let plate_h = sink + bearing_w + lip
  let height = hub_h + plate_h
  // why: the bevel is small, so that the teeth bear on each other over nearly the whole thickness
  let bevel = 0.3 mm

  // Each 608 is pushed in from below, up against a lip under the top face. A round window in the lip shows it.
  let bearing_z = hub_h + sink
  let pocket_r = bearing_r + 0.15 mm
  let open_r = 9.8 mm
  // The two weights sit this far from the axis, as close to the middle bearing as a wall between them allows
  let weight_x = %(wx).1f mm
  // why: sprung leaves squeeze each bearing against the solid wall opposite, so a loose or a tight printer still holds it. The middle bearing is pressed toward one side of the waist, and each weight outward, toward its tip, where the spin also throws it.
  param grip = 0.3 mm in 0.15..0.45 mm "Leaf squeeze on the bearing"
  let leaf = 1.2 mm
  let leaf_slot = 1.4 mm
  let leaf_out = pocket_r + leaf
  let slot_out = leaf_out + leaf_slot
  let leaf_h = 4 mm
  let leaf_half = 26.5 deg
  let mid_at = 32 deg
  let end_at = 62 deg
  let fan = formula(a, b, is: polygon([[0, 0], [40 mm * cos(a), 40 mm * sin(a)], [40 mm * cos((a + b) / 2), 40 mm * sin((a + b) / 2)], [40 mm * cos(b), 40 mm * sin(b)]]))
  let bay_ring = formula(r_out, is: (circle(r: r_out) - circle(r: 9 mm)) & fan(-leaf_half, leaf_half))
  // A bay for every leaf: two beside the middle pocket, on one side of the waist, and two on the inner side of each weight's pocket
  let bays = formula(r_out, is: turn(bay_ring(r_out), 90 deg - mid_at) + turn(bay_ring(r_out), 90 deg + mid_at) + move(turn(bay_ring(r_out), 180 deg - end_at) + turn(bay_ring(r_out), 180 deg + end_at), by: [weight_x, 0]) + move(turn(bay_ring(r_out), end_at) + turn(bay_ring(r_out), -end_at), by: [-weight_x, 0]))
  let leaf_one = formula(is: ((circle(r: leaf_out) - circle(r: pocket_r)) & fan(-leaf_half - 3 deg, leaf_half - 3 deg)) + ((circle(r: leaf_out - 0.1 mm) - circle(r: bearing_r - grip)) & fan(leaf_half - 14 deg, leaf_half - 6 deg)))
  // why: a low ridge at the mouth of each weight's pocket, on the tip side, stands in under the weight's edge. The leaves push the weight outward over it, so the weight has to be pushed back against them before it can drop out.
  let ridge = 0.25 mm
  let ridge_h = 0.8 mm

  // The click ring under the rotor: a round hub about the axis with shallow notches, which the body's pawl rattles over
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

  // The middle pocket, open below through the click ring, with the lip above it
  sketch pocket_section on xz {
    half = polygon([[0, -1 mm], [pocket_r + 0.6 mm, -1 mm], [pocket_r + 0.6 mm, 0], [pocket_r, 0.6 mm], [pocket_r, bearing_z + bearing_w], [open_r, bearing_z + bearing_w], [open_r, height - 0.4 mm], [open_r + 0.4 mm, height], [open_r + 0.4 mm, height + 1 mm], [0, height + 1 mm]])
  }
  pocket = cut(pocket_section, axis: y)
  // The pockets for the weights, open on the underside
  sketch pocket_1_section on xz {
    half = polygon([[weight_x, hub_h - 1 mm], [weight_x + pocket_r + 0.5 mm, hub_h - 1 mm], [weight_x + pocket_r + 0.5 mm, hub_h], [weight_x + pocket_r, hub_h + 0.5 mm], [weight_x + pocket_r, bearing_z + bearing_w], [weight_x + open_r, bearing_z + bearing_w], [weight_x + open_r, height - 0.4 mm], [weight_x + open_r + 0.4 mm, height], [weight_x + open_r + 0.4 mm, height + 1 mm], [weight_x, height + 1 mm]])
  }
  pocket_1 = cut(pocket_1_section, axis: y, at: weight_x)
  sketch pocket_2_section on xz {
    half = polygon([[-weight_x, hub_h - 1 mm], [-weight_x + pocket_r + 0.5 mm, hub_h - 1 mm], [-weight_x + pocket_r + 0.5 mm, hub_h], [-weight_x + pocket_r, hub_h + 0.5 mm], [-weight_x + pocket_r, bearing_z + bearing_w], [-weight_x + open_r, bearing_z + bearing_w], [-weight_x + open_r, height - 0.4 mm], [-weight_x + open_r + 0.4 mm, height], [-weight_x + open_r + 0.4 mm, height + 1 mm], [-weight_x, height + 1 mm]])
  }
  pocket_2 = cut(pocket_2_section, axis: y, at: -weight_x)

  // A bay behind each leaf, open at the top face. Below the leaves its wall closes in again in 45 degree steps, so that it prints without supports when the rotor lies top face down.
  sketch bay_plan on xy(height) { all = bays(slot_out) }
  bay = cut(bay_plan, depth: height - hub_h - 2.4 mm)
  sketch step_1 on xy(hub_h + 2.4 mm) { all = bays(slot_out - 0.4 mm) }
  close_1 = cut(step_1, depth: 0.4 mm)
  sketch step_2 on xy(hub_h + 2 mm) { all = bays(slot_out - 0.8 mm) }
  close_2 = cut(step_2, depth: 0.4 mm)
  sketch step_3 on xy(hub_h + 1.6 mm) { all = bays(slot_out - 1.2 mm) }
  close_3 = cut(step_3, depth: 0.4 mm)
  sketch step_4 on xy(hub_h + 1.2 mm) { all = bays(slot_out - 1.6 mm) }
  close_4 = cut(step_4, depth: 0.4 mm)
  sketch step_5 on xy(hub_h + 0.8 mm) { all = bays(slot_out - 2 mm) }
  close_5 = cut(step_5, depth: 0.4 mm)

  // The leaves: each joins the bay's wall at one end and is free at the other, with a pad near the free end that presses on the bearing
  sketch leaf_plan on xy(height - leaf_h) {
    all = turn(leaf_one(), 90 deg - mid_at) + turn(leaf_one(), 90 deg + mid_at) + move(turn(leaf_one(), 180 deg - end_at) + turn(leaf_one(), 180 deg + end_at), by: [weight_x, 0]) + move(turn(leaf_one(), end_at) + turn(leaf_one(), -end_at), by: [-weight_x, 0])
  }
  leaves = extrude(leaf_plan, leaf_h)

  // A lead-in under the pads, for the bearings coming up from below
  sketch pad_section on xz {
    half = polygon([[0, height - leaf_h - 0.1 mm], [bearing_r + 0.1 mm, height - leaf_h - 0.1 mm], [bearing_r - grip - 0.15 mm, height - leaf_h + 0.7 mm], [0, height - leaf_h + 0.7 mm]])
  }
  pad_lead = cut(pad_section, axis: y)
  sketch pad_1_section on xz {
    half = polygon([[weight_x, height - leaf_h - 0.1 mm], [weight_x + bearing_r + 0.1 mm, height - leaf_h - 0.1 mm], [weight_x + bearing_r - grip - 0.15 mm, height - leaf_h + 0.7 mm], [weight_x, height - leaf_h + 0.7 mm]])
  }
  pad_1_lead = cut(pad_1_section, axis: y, at: weight_x)
  sketch pad_2_section on xz {
    half = polygon([[-weight_x, height - leaf_h - 0.1 mm], [-weight_x + bearing_r + 0.1 mm, height - leaf_h - 0.1 mm], [-weight_x + bearing_r - grip - 0.15 mm, height - leaf_h + 0.7 mm], [-weight_x, height - leaf_h + 0.7 mm]])
  }
  pad_2_lead = cut(pad_2_section, axis: y, at: -weight_x)

  // The ridges that the weights snap past
  sketch ridge_plan on xy(hub_h) {
    one = (circle(r: pocket_r + 0.6 mm) - circle(r: bearing_r + 0.15 mm - ridge)) & fan(-20 deg, 20 deg)
    both = move(one, by: [weight_x, 0]) + move(turn(one, 180 deg), by: [-weight_x, 0])
  }
  ridges = extrude(ridge_plan, ridge_h)

  // Timing marks: on assembly a dotted tip of one rotor goes into a dotted gap at the other rotor's waist
  tip_dot_1 = hole(bevel_high.top, at: [%(tip_dot).2f mm, 0], d: 1.4 mm, depth: 0.5 mm)
  tip_dot_2 = hole(bevel_high.top, at: [-%(tip_dot).2f mm, 0], d: 1.4 mm, depth: 0.5 mm)
  waist_dot_1 = hole(bevel_high.top, at: [0, %(waist_dot).2f mm], d: 1.4 mm, depth: 0.5 mm)
  waist_dot_2 = hole(bevel_high.top, at: [0, -%(waist_dot).2f mm], d: 1.4 mm, depth: 0.5 mm)

  frame print_bed = place(bevel_high.top, at: [0, 0])
  frame axis = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
  // why: the second rotor hangs on this frame, which is a quarter turn round, so that both joints read 0 where the two mesh
  frame axis_quarter = place(origin: [0, 0, 0], z: [0, 0, 1], x: [0, -1, 0])
  // Where each weight sits
  frame seat_1 = place(origin: [weight_x, 0, bearing_z], z: [0, 0, 1], x: [1, 0, 0])
  frame seat_2 = place(origin: [-weight_x, 0, bearing_z], z: [0, 0, 1], x: [1, 0, 0])
}
'''
b = ov.b
vals = dict(n=N, a=A, b=b, m=m, pa=PA, add=ADD, ded=DED, half_bl=BL/4, full=pts(full), inset=pts(inset), wx=WX,
            k1=b/A, k2=A/b, tip_dot=A-DED-1.9, waist_dot=b-DED-1.9)
out = sys.argv[1]
for fn, name, color in (('gear_a.part.txt', 'Rotor A', '#efe6d2'), ('gear_b.part.txt', 'Rotor B', '#f26a1b')):
    open(out+'/'+fn, 'w').write(TEMPLATE % dict(vals, name=name, color=color))
print('wrote rotors: e %.3f b %.3f C %.3f module %.3f pitch %.3f add %.2f ded %.2f points %d tip width %.2f' % (E, b, ov.C, m, pitch, ADD, DED, len(full), tipw))
