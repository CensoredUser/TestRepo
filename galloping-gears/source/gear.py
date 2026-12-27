import numpy as np, math, sys, json

A_SEMI = 22.5
ECC = 1/3
C = A_SEMI*ECC
B_SEMI = A_SEMI*math.sqrt(1-ECC*ECC)
P_SEMI = A_SEMI*(1-ECC*ECC)
D = 2*A_SEMI

# dense arc-length table, phi = true anomaly from the near vertex (+x), focus at origin
M = 400001
PHI = np.linspace(0, 2*math.pi, M)
RR = P_SEMI/(1+ECC*np.cos(PHI))
XY = np.stack([RR*np.cos(PHI), RR*np.sin(PHI)], 1)
SEG = np.linalg.norm(np.diff(XY, axis=0), axis=1)
S = np.concatenate([[0], np.cumsum(SEG)])
PERIM = S[-1]

def at_s(s):
    s = s % PERIM
    phi = np.interp(s, S, PHI)
    r = P_SEMI/(1+ECC*math.cos(phi))
    p = np.array([r*math.cos(phi), r*math.sin(phi)])
    # tangent, by the ellipse's own parameter
    cE = (p[0]+C)/A_SEMI; sE = p[1]/B_SEMI
    t = np.array([-A_SEMI*sE, B_SEMI*cE]); t /= np.linalg.norm(t)
    n = np.array([t[1], -t[0]])   # outward for a counterclockwise curve
    rho = (A_SEMI**2*sE**2 + B_SEMI**2*cE**2)**1.5/(A_SEMI*B_SEMI)
    return p, t, n, rho, phi

def inv(x): return math.tan(x)-x

def tooth_local(R, m, thick, add, ded, pa, tipq, rootq, inset=0.0, nfl=4):
    """points of one tooth, from its left root to its right root, in (u along the curve, v outward) from the pitch point"""
    Rb = R*math.cos(pa)
    ra = R+add-inset
    rf = R-ded
    psi = (thick/2 - inset)/R
    def th(r):
        if r <= Rb: ar = 0.0
        else: ar = math.acos(Rb/r)
        return psi + inv(pa) - inv(ar)
    rs = []
    r0 = rf+rootq
    r1 = ra-tipq
    rs.append(r0)
    lo = max(r0, Rb)
    if lo > r0+1e-6: rs.append(lo)
    for k in range(1, nfl+1):
        rs.append(lo+(r1-lo)*k/nfl)
    right = [(r, th(r)) for r in rs]          # right flank, root to tip, angle from the tooth's middle
    tip_half = th(r1) - tipq/ra
    if tip_half < 0.15/ra: tip_half = 0.15/ra
    pts = []
    # left side: root chamfer, flank, tip
    pts.append((rf, -(th(r0)+rootq/rf)))
    for r, t in right: pts.append((r, -t))
    pts.append((ra, -tip_half))
    pts.append((ra, tip_half))
    for r, t in reversed(right): pts.append((r, t))
    pts.append((rf, th(r0)+rootq/rf))
    out = [(r*math.sin(t), r*math.cos(t)-R) for r, t in pts]
    return out, 2*ra*th(ra)

def gear_outline(N=17, add=2.0, ded=2.45, pa=math.radians(25), backlash=0.4, tipq=0.5, rootq=0.45, inset=0.0):
    pitch = PERIM/N
    m = pitch/math.pi
    thick = pitch/2 - backlash/2
    pts = []
    tipw = []
    for i in range(N):
        s = i*pitch
        p, t, n, rho, phi = at_s(s)
        loc, tw = tooth_local(rho, m, thick, add, ded, pa, tipq, rootq, inset)
        tipw.append(tw)
        for u, v in loc:
            pts.append(p + u*t + v*n)
        # one point in the middle of the root, between this tooth and the next
        pm, tm, nm, rm, _ = at_s(s+pitch/2)
        pts.append(pm - ded*nm)
    return np.array(pts), m, pitch, min(tipw)

def dense(poly, step=0.08):
    out = []
    n = len(poly)
    for i in range(n):
        a = poly[i]; b = poly[(i+1) % n]
        L = np.linalg.norm(b-a)
        k = max(1, int(math.ceil(L/step)))
        for j in range(k):
            out.append(a+(b-a)*j/k)
    return np.array(out)

def rot(pts, ang):
    c, s = math.cos(ang), math.sin(ang)
    return pts @ np.array([[c, s], [-s, c]])

def inside(pts, poly):
    """which of pts lie inside poly (even-odd)"""
    x = pts[:, 0][:, None]; y = pts[:, 1][:, None]
    x1 = poly[:, 0][None, :]; y1 = poly[:, 1][None, :]
    x2 = np.roll(poly[:, 0], -1)[None, :]; y2 = np.roll(poly[:, 1], -1)[None, :]
    cond = (y1 > y) != (y2 > y)
    with np.errstate(divide='ignore', invalid='ignore'):
        xi = x1 + (y-y1)*(x2-x1)/(y2-y1)
    hit = cond & (x < xi)
    return hit.sum(1) % 2 == 1

def beta_of(alpha, k=(1+ECC)/(1-ECC)):
    """gear B's angle for gear A's angle, both counterclockwise, 0 = A's near tooth on the line of centers"""
    phi1 = alpha
    phi2 = 2*math.atan2(k*math.cos(phi1/2), math.sin(phi1/2))
    return math.pi + phi2

class Pair:
    def __init__(self, poly):
        self.poly = poly
        self.dn = dense(poly)
    def world(self, alpha, beta):
        Ap = rot(self.poly, alpha) + np.array([-A_SEMI, 0]); Ad = rot(self.dn, alpha) + np.array([-A_SEMI, 0])
        Bp = rot(self.poly, beta) + np.array([A_SEMI, 0]); Bd = rot(self.dn, beta) + np.array([A_SEMI, 0])
        return Ap, Ad, Bp, Bd
    def near(self, d):
        return d[(np.abs(d[:, 0]) < 13) & (np.abs(d[:, 1]) < 16)]
    def overlap(self, alpha, beta):
        Ap, Ad, Bp, Bd = self.world(alpha, beta)
        a = self.near(Ad); b = self.near(Bd)
        return bool(inside(b, Ap).any() or inside(a, Bp).any())
    def gap(self, alpha, beta):
        Ap, Ad, Bp, Bd = self.world(alpha, beta)
        a = self.near(Ad); b = self.near(Bd)
        d = np.sqrt(((a[:, None, :]-b[None, :, :])**2).sum(2))
        return d.min()
    def play(self, alpha, beta, lim=math.radians(8)):
        res = []
        for sgn in (1, -1):
            lo, hi = 0.0, lim
            if not self.overlap(alpha, beta+sgn*hi):
                res.append(None); continue
            for _ in range(14):
                mid = (lo+hi)/2
                if self.overlap(alpha, beta+sgn*mid): hi = mid
                else: lo = mid
            res.append(lo)
        return res

if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 17
    add = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
    ded = float(sys.argv[3]) if len(sys.argv) > 3 else 2.45
    pa = float(sys.argv[4]) if len(sys.argv) > 4 else 25
    bl = float(sys.argv[5]) if len(sys.argv) > 5 else 0.4
    step = float(sys.argv[6]) if len(sys.argv) > 6 else 2.0
    poly, m, pitch, tipw = gear_outline(N, add, ded, math.radians(pa), bl)
    print('perimeter %.3f  module %.3f  pitch %.3f  points %d  narrowest tip %.2f' % (PERIM, m, pitch, len(poly), tipw))
    pr = Pair(poly)
    worst_gap = 9; worst_play = 0; lost = 0; hits = 0; plays = []
    for deg in np.arange(0, 360, step):
        al = math.radians(deg); be = beta_of(al)
        if pr.overlap(al, be):
            hits += 1; print('OVERLAP at', deg); continue
        g = pr.gap(al, be)
        pl = pr.play(al, be)
        worst_gap = min(worst_gap, g)
        if pl[0] is None or pl[1] is None:
            lost += 1; print('no stop within 8 deg at', deg, pl); continue
        tot = math.degrees(pl[0]+pl[1])
        plays.append((deg, tot, math.degrees(pl[0]), math.degrees(pl[1]), g))
        worst_play = max(worst_play, tot)
    print('poses %d  overlaps %d  out of mesh %d  smallest gap %.3f mm  largest play of gear B %.2f deg' % (len(np.arange(0, 360, step)), hits, lost, worst_gap, worst_play))
    pa_ = np.array(plays)
    print('play of B: min %.2f deg, mean %.2f deg' % (pa_[:, 1].min(), pa_[:, 1].mean()))
    for row in plays[::max(1, len(plays)//24)]:
        print('  A %5.1f  play %.2f (+%.2f / -%.2f) deg  gap %.2f mm' % row)
