import numpy as np, math, sys

class Oval:
    """Pitch curve r(th) = p/(1 - e cos 2th): an oval that turns about its middle, long radius a along x.
    Two identical ones mesh with centers a+b apart, the second a quarter turn round."""
    def __init__(self, a, e, M=400001):
        self.a = a; self.e = e; self.p = a*(1-e); self.b = self.p/(1+e); self.C = self.a+self.b
        self.TH = np.linspace(0, 2*math.pi, M)
        R = self.r(self.TH)
        XY = np.stack([R*np.cos(self.TH), R*np.sin(self.TH)], 1)
        self.S = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(XY, axis=0), axis=1))])
        self.PERIM = self.S[-1]
        # gear B's angle for gear A's angle: d beta = -(r1/r2) d alpha, beta(0) = 90 deg
        r1 = self.r(self.TH); f = r1/(self.C-r1)
        self.BETA = math.pi/2 - np.concatenate([[0], np.cumsum((f[1:]+f[:-1])/2*np.diff(self.TH))])
    def r(self, th): return self.p/(1-self.e*np.cos(2*th))
    def d1(self, th): return -self.p*2*self.e*np.sin(2*th)/(1-self.e*np.cos(2*th))**2
    def d2(self, th):
        u = 1-self.e*np.cos(2*th)
        return -self.p*(4*self.e*np.cos(2*th)/u**2 - 8*self.e**2*np.sin(2*th)**2/u**3)
    def at_s(self, s):
        s = s % self.PERIM
        th = float(np.interp(s, self.S, self.TH))
        r = float(self.r(th)); r1 = float(self.d1(th)); r2 = float(self.d2(th))
        p = np.array([r*math.cos(th), r*math.sin(th)])
        t = np.array([r1*math.cos(th)-r*math.sin(th), r1*math.sin(th)+r*math.cos(th)]); t /= np.linalg.norm(t)
        n = np.array([t[1], -t[0]])
        den = r*r+2*r1*r1-r*r2
        rho = (r*r+r1*r1)**1.5/den if den > 1e-9 else 1e6
        return p, t, n, min(rho, 1e6), th
    def beta_of(self, alpha):
        k = math.floor(alpha/(2*math.pi)); x = alpha-k*2*math.pi
        return float(np.interp(x, self.TH, self.BETA)) - k*2*math.pi

def inv(x): return math.tan(x)-x

def tooth_local(R, thick, add, ded, pa, tipq, rootq, inset=0.0, nfl=4):
    Rb = R*math.cos(pa); ra = R+add-inset; rf = R-ded
    psi = (thick/2-inset)/R
    def th(r):
        ar = 0.0 if r <= Rb else math.acos(Rb/r)
        return psi+inv(pa)-inv(ar)
    r0 = rf+rootq; r1 = ra-tipq
    rs = [r0]; lo = max(r0, Rb)
    if lo > r0+1e-6: rs.append(lo)
    for k in range(1, nfl+1): rs.append(lo+(r1-lo)*k/nfl)
    right = [(r, th(r)) for r in rs]
    tip_half = th(r1)-tipq/ra
    if tip_half < 0.15/ra: tip_half = 0.15/ra
    pts = [(rf, -(th(r0)+rootq/rf))]
    for r, t in right: pts.append((r, -t))
    pts.append((ra, -tip_half)); pts.append((ra, tip_half))
    for r, t in reversed(right): pts.append((r, t))
    pts.append((rf, th(r0)+rootq/rf))
    return [(r*math.sin(t), r*math.cos(t)-R) for r, t in pts], 2*ra*th(ra)

def outline(ov, N, add, ded, pa, backlash, tipq=0.45, rootq=0.4, inset=0.0):
    pitch = ov.PERIM/N; m = pitch/math.pi; thick = pitch/2-backlash/2
    pts = []; tipw = []
    for i in range(N):
        s = i*pitch
        p, t, n, rho, th = ov.at_s(s)
        loc, tw = tooth_local(rho, thick, add, ded, pa, tipq, rootq, inset)
        tipw.append(tw)
        for u, v in loc: pts.append(p+u*t+v*n)
        pm, tm, nm, rm, _ = ov.at_s(s+pitch/2)
        pts.append(pm-ded*nm)
    return np.array(pts), m, pitch, min(tipw)

def dense(poly, step=0.08):
    out = []
    n = len(poly)
    for i in range(n):
        a = poly[i]; b = poly[(i+1) % n]
        k = max(1, int(math.ceil(np.linalg.norm(b-a)/step)))
        for j in range(k): out.append(a+(b-a)*j/k)
    return np.array(out)

def rot(pts, ang):
    c, s = math.cos(ang), math.sin(ang)
    return pts @ np.array([[c, s], [-s, c]])

def inside(pts, poly):
    x = pts[:, 0][:, None]; y = pts[:, 1][:, None]
    x1 = poly[:, 0][None, :]; y1 = poly[:, 1][None, :]
    x2 = np.roll(poly[:, 0], -1)[None, :]; y2 = np.roll(poly[:, 1], -1)[None, :]
    cond = (y1 > y) != (y2 > y)
    with np.errstate(divide='ignore', invalid='ignore'):
        xi = x1+(y-y1)*(x2-x1)/(y2-y1)
    return (cond & (x < xi)).sum(1) % 2 == 1

class Pair:
    def __init__(self, ov, poly):
        self.ov = ov; self.poly = poly; self.dn = dense(poly)
        self.wx = (ov.a-ov.b)/2+7; self.wy = 24
    def world(self, al, be):
        h = self.ov.C/2
        return (rot(self.poly, al)+np.array([-h, 0]), rot(self.dn, al)+np.array([-h, 0]),
                rot(self.poly, be)+np.array([h, 0]), rot(self.dn, be)+np.array([h, 0]))
    def near(self, d): return d[(np.abs(d[:, 0]) < self.wx) & (np.abs(d[:, 1]) < self.wy)]
    def overlap(self, al, be):
        Ap, Ad, Bp, Bd = self.world(al, be)
        a = self.near(Ad); b = self.near(Bd)
        return bool(inside(b, Ap).any() or inside(a, Bp).any())
    def gap(self, al, be):
        Ap, Ad, Bp, Bd = self.world(al, be)
        a = self.near(Ad); b = self.near(Bd)
        best = 9
        for i in range(0, len(a), 400):
            d = np.sqrt(((a[i:i+400, None, :]-b[None, :, :])**2).sum(2)); best = min(best, d.min())
        return best
    def play(self, al, be, lim=math.radians(8)):
        res = []
        for sgn in (1, -1):
            lo, hi = 0.0, lim
            if not self.overlap(al, be+sgn*hi): res.append(None); continue
            for _ in range(14):
                mid = (lo+hi)/2
                if self.overlap(al, be+sgn*mid): hi = mid
                else: lo = mid
            res.append(lo)
        return res

def study(a, e, N, add_k=0.78, ded_k=0.95, pa=25, bl=0.6, step=2.0, quiet=False):
    ov = Oval(a, e)
    pitch = ov.PERIM/N; m = pitch/math.pi
    poly, m, pitch, tipw = outline(ov, N, add_k*m, ded_k*m, math.radians(pa), bl)
    pr = Pair(ov, poly)
    hits = lost = 0; wg = 9; plays = []
    for deg in np.arange(0, 360, step):
        al = math.radians(deg); be = ov.beta_of(al)
        if pr.overlap(al, be): hits += 1; continue
        g = pr.gap(al, be); wg = min(wg, g)
        pl = pr.play(al, be)
        if pl[0] is None or pl[1] is None: lost += 1; continue
        plays.append((deg, math.degrees(pl[0]+pl[1]), math.degrees(pl[0]), math.degrees(pl[1]), g))
    P = np.array(plays) if plays else np.zeros((1, 5))
    rho_tip = ov.at_s(0)[3]
    print('a %.2f e %.3f b %.2f C %.2f perim %.1f N %d m %.3f pitch %.2f add %.2f ded %.2f pa %d bl %.2f | tip width %.2f rho_tip %.1f (z_eq %.1f) | poses %d overlaps %d lost %d min gap %.3f play %.2f..%.2f deg (one side min %.2f) | ratio %.3f | full turn beta %.4f deg'
          % (a, e, ov.b, ov.C, ov.PERIM, N, m, pitch, add_k*m, ded_k*m, pa, bl, tipw, rho_tip, 2*rho_tip/m, len(np.arange(0, 360, step)), hits, lost, wg, P[:, 1].min(), P[:, 1].max(), min(P[:, 2].min(), P[:, 3].min()), ov.a/ov.b, math.degrees(ov.beta_of(2*math.pi-1e-9))))
    return ov, poly

if __name__ == '__main__':
    for a, e, N, pa in [(40.5, 1/3, 26, 25), (40.5, 1/3, 30, 25), (40.5, 0.25, 30, 25), (40.5, 0.25, 34, 25), (40.5, 0.25, 30, 20), (40.5, 0.3, 30, 25)]:
        study(a, e, N, pa=pa, step=3.0)
