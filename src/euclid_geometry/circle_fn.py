from euclid_geometry.point_fn import rotate90
import math
import cmath
from enum import Enum

from .aux import EPSILON, is_zero, approx
from .mathtools import angle_normalize
from .point import Point, point, _symmetry
from .shape import(
    LineLike, 
    CircleShape, CircleLike, 
    CircleRelation, LineCircleRelation, PointLike
)

from .line_fn import (
    _projection_p_on_l, _distance_l_p,
    _report,
    _intersection_ll
)

######################################
#### Line <---> Circle ###############
######################################

def _position_lc(line:LineLike, circle:CircleLike, eps:float=EPSILON) -> LineCircleRelation:    
    c,t = circle
    radius = abs(t - c)
    d = _distance_l_p( line, c )
    if d > radius + eps:         return LineCircleRelation.DISJOIN 
    if is_zero(d - radius, eps): return LineCircleRelation.TANGENT
    return LineCircleRelation.SECANT

def _intersection_lc(line:LineLike, circle:CircleLike, eps:float=EPSILON) -> list[Point]:
    pa, pb = line
    c, p = circle
    # radius of the circle
    r = abs(c - p)
    # direction vector of the line (pa -> pb)
    ab = pb - pa
    abx, aby = ab.real, ab.imag
    lab2 = abx * abx + aby * aby
    
    # degenerate line: pa == pb
    if lab2 < eps*eps: return []

    # unit vector of the line
    lab = math.sqrt(lab2)
    ex, ey = abx / lab, aby / lab

    # projection of the center c on the line (pa, pb)
    zh = _projection_p_on_l( (pa, pb), c)
    dh = abs(c - zh) # distance from the center to the line

    # no intersection: the line is too far from the circle
    if dh > r + eps: return []
    
    # tangency: a single point (returned twice)
    if abs(dh -r) <= eps: return [zh]

    # general case: two intersection points.
    # half-chord length, measured from the foot of the perpendicular
    h2 = r * r - dh * dh
    R2 = max(r * r, lab2)
    if h2 < -eps * R2: # numerically negative => no real solution
        return []
    if h2 < 0: h2 = 0
    
    h = math.sqrt(h2)

    xh, yh = zh.real, zh.imag
    x1 = xh + h * ex
    y1 = yh + h * ey
    x2 = xh - h * ex
    y2 = yh - h * ey

    z1 = Point(x1, y1)
    z2 = Point(x2, y2)

    a1 = angle_normalize( (z1 - c).argument )
    a2 = angle_normalize( (z2 - c).argument )
    if a1 <= a2 : return [z1, z2]
    return [z2, z1]


def _lines_secant_circle(o:Point, r:float, l1:LineLike, l2:LineLike):
    i = _intersection_ll(l1, l2)
    if i is None:
        # fallback (in theory never reached)
        return _lines_parallel_circle(o, r, l1, l2)
    a, b = l1
    c, d = l2
    s = 1 if (b - a) ^ (d - c) >= 0 else -1
    u = _report(l1, 1, i)
    up = _report(l1, -1, i)
    v = _report(l2, s, i)
    vp = _report(l2, -s, i)
    return _circle_sector_signature(i, u, up, v, vp, o, r)

    
def _lines_parallel_circle(o: Point, r: float, l1: LineLike, l2: LineLike):
    a, b = l1
    c, d = l2
    d1 = _distance_l_p((a, b), o)  # dist(o, L1)
    d2 = _distance_l_p((c, d), o)  # dist(o, L2)
    D = _distance_l_p((a, b), c)  # distance between the parallel lines

    inside_strip = approx(d1 + d2, D)  # o between L1 and L2
    outside_strip = approx(abs(d1 - d2), D)  # o on the same side

    mn, mx = min(d1, d2), max(d1, d2)
    nearer_is_L1 = d1 <= d2  # if equal, side L1
    OUT = 2 if nearer_is_L1 else 3  # outer sector on the near side

    if inside_strip:
        if r < mn and not approx(r, mn): return (1,)
        if approx(r, mn): return (1, OUT)
        if r > mn and r < mx: return (1, OUT)
        # r >= mx  (tangent to the farthest line, or beyond)
        return (1, 2, 3)

    if outside_strip:
        if r < mn and not approx(r, mn): return (OUT,)
        if approx(r, mn): return (OUT, 1)
        if r > mn and r < mx: return (OUT, 1)
        # r >= mx
        return (1, 2, 3)

    # numerical grey zone: the nearest scenario is chosen
    if abs((d1 + d2) - D) <= abs(abs(d1 - d2) - D):
        # traiter comme inside_strip
        if r < mn and not approx(r, mn): return (1,)
        if approx(r, mn): return (1, OUT)
        if r > mn and r < mx: return (1, OUT)
        return (1, 2, 3)
    # traiter comme outside_strip
    if r < mn and not approx(r, mn): return (OUT,)
    if approx(r, mn): return (OUT, 1)
    if r > mn and r < mx: return (OUT, 1)
    return (1, 2, 3)


def _circle_sector_signature(i:Point, u:Point, up:Point, v:Point, vp:Point, o:Point, r:float):
    # 0) circle containing the vertex i -> 4 sectors
    if abs(o - i) <= r + EPSILON:
        return (1, 2, 3, 4)
    # helper orientation strict / non-strict
    def in_open(i: Point, a:Point, b:Point, p: Point):
        return ( (a - i)^(p - i) ) > 0 and ( (b - i)^( p - i) ) <= 0
    # 1) strict sector of the center (k0)
    k0 = (in_open(i, u,   v, o) and 1) or (
          in_open(i, v,  up, o) and 2) or (
          in_open(i, up, vp, o) and 3) or (
          in_open(i, vp, u,  o) and 4) or 0
    # 0 = center on a border (limit case)

    # 2) distances to the underlying LINES (not to the 4 rays)
    #    L1 = (a,b) porte u/up ; L2 = (c,d) porte v/vp
    #    IMPORTANT: only once per line.
    D1 = _distance_l_p( (u, up), o) # distance to the line L1
    D2 = _distance_l_p( (v, vp), o) # distance to the line L2
    T1 = D1 <= r + EPSILON
    T2 = D2 <= r + EPSILON

    # 3) if k0 is known: only the two borders of k0
    if k0 == 1:
        if T1 and not T2 : return (4, 1) # touche u
        if T2 and not T1 : return (1, 2) # touche v
        if T1 and T2     : return (4, 1, 2) # touch both u and v
        return (1,)
    elif k0 == 2:
        if T2 and not T1 : return (1, 2) # v
        if T1 and not T2 : return (2, 3) # up
        if T1 and T2     : return (1, 2, 3)
        return (2,)
    elif k0 == 3:
        if T1 and not T2 : return (2, 3)  # up
        if T2 and not T1 : return (3, 4)  # vp
        if T1 and T2     : return (2, 3, 4)
        return (3,)
    elif k0 == 4:
        if T2 and not T1 : return (3, 4)  # vp
        if T1 and not T2 : return (4, 1)  # u
        if T1 and T2     : return (3, 4, 1)
        return (4,)
    
    # 4) limit case: center on a border.
    #    Avoid counting twice by grouping by LINE:
    Tu = _distance_l_p((i, u), o) <= r + EPSILON
    Tv = _distance_l_p((i, v), o) <= r + EPSILON
    Tup = _distance_l_p((i, up), o) <= r + EPSILON
    Tvp = _distance_l_p((i, vp), o) <= r + EPSILON
    L1_touched = Tu or Tup  # only once for the line L1
    L2_touched = Tv or Tvp  # same for L2
    if L1_touched and not L2_touched:
        # tangent to L1 only -> exactly 2 sectors,
        # choose the adjacent pair on the side of o.
        # The sector "on the right" of the border is used.
        # Here, the safest pair is returned: "4/1" (side u)
        return (4, 1)
    if L2_touched and not L1_touched: return (1, 2)
    if L1_touched and L2_touched:
        # tangent to both lines while the center is on a border:
        # reasonably 3 sectors (real geometry)
        return (4, 1, 2)
    # no tangency detected -> 1 neighbouring sector
    return (1,)


def _circles_position(o1: Point, r1: float, o2: Point, r2: float, eps: float = EPSILON):
    d = abs(o2 - o1)
    rp = r1 + r2
    rm = abs(r1 - r2)

    # same center?
    if is_zero(d, eps):
        return (
            CircleRelation.IDENTICAL
            if is_zero(r1 - r2, eps)
            else CircleRelation.CONCENTRIC
        )

    # compare d with r1+r2 and |r1-r2|
    if d > rp + eps: return CircleRelation.DISJOINT_EXT
    if is_zero(d - rp, eps): return CircleRelation.TANGENT_EXT
    if d < rp - eps and d > rm + eps: return CircleRelation.SECANT
    if is_zero(d - rm, eps): return CircleRelation.TANGENT_INT
    # d < |r1-r2| - EPS
    return CircleRelation.DISJOINT_INT




######################################
#### Circle <---> Circle #############
######################################
def _intersection_cc(c1:CircleLike, c2:CircleLike, eps:float=EPSILON) -> list[Point]:
    ca, pa = c1
    cb, pb = c2
    ra = abs(ca - pa); rb = abs(cb - pb)
    
    dc = cb - ca
    dx, dy = (dc.real, dc.imag)
    d2 = dx*dx + dy*dy
    d = math.sqrt(d2)

    # (almost) concentric: no intersection point, or infinitely
    # many if the circles coincide; empty list is returned in both cases
    if d < eps:
        return []
    
    # simple relative positions: too far apart, or one inside the other
	# without contact (these tests avoid spurious negative roots)
    if d > ra + rb + eps:        # to far
        return []
    if d < abs(ra - rb) - eps:   # one is inside other
        return []

    # --calculate--
    # projection of the intersection points on the line of centers
    a = (ra*ra - rb*rb + d2) / (2 * d)
    # tangent
    if abs(d - (ra + rb)) <= eps or abs(d - abs(ra - rb)) <= eps:
        k = (ra / d) if (a >= 0) else (-ra / d)
        P = ca + k * dc
        return [P]

    h2 = ra*ra - a*a
    # relative tolerance on h2
    R2 = max(ra*ra, rb*rb, d2)
    if h2 < -eps * R2:
        # numerically negative -> no real solution
        return []
    if h2 < 0:
        # slightly negative because of rounding errors
        h2 = 0
    # "middle" point on the line (ca -> cb)
    ux = dx/d; uy = dy/d # unit vector ca -> cb
    mx = ca.real + a*ux
    my = ca.imag + a*uy
    h = math.sqrt(h2)
    # h~ 0: tangent
    if h < eps*d:
        P = Point(mx, my)
        return [P]
    # unit normal vector
    px, py = (-uy, ux)
    x1 = mx + h*px
    y1 = my + h*py
    x2 = mx - h*px
    y2 = my - h*py
    z1 = Point(x1, y1); z2 = Point(x2, y2)
    # ordered by increasing angle around ca    
    _c1 = angle_normalize( (z1 - ca).argument )
    _c2 = angle_normalize( (z2 - ca).argument )
    if _c1 <= _c2:
        return [z1, z2]
    return [z2, z1]
    

def _antipode(c:complex, pt:complex) -> complex:
    return 2*c - pt


def _radius(c:Point, radius:float) -> CircleShape:
    return CircleShape(c, c + Point(radius, 0))


def _tangent_points_from( circle:CircleLike, pt:Point ):
    center, t = circle
    o = point.midpoint(center, pt)
    return _intersection_cc( (o, center), circle )

def _radical_center(c1: CircleLike, c2: CircleLike):
    o1, p1 = c1[0], c1[1]
    o2, p2 = c2[0], c2[1]
    r1 = abs(o1 - p1)
    r2 = abs(o2 - p2)
    d = abs(o1 - o2)
    h = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    return h * (o2 - o1) / d + o1

def _radical_center3(c1: CircleLike, c2: CircleLike, c3: CircleLike | None = None):
    if c3 is None:
        return _radical_center(c1, c2)
    t1, t2 = _radical_axis(c1, c2)
    t3, t4 = _radical_axis(c3, c2)
    return _intersection_ll((t1, t2), (t3, t4))
    
def _radical_axis(c1: CircleLike, c2: CircleLike):
    o1 = c1[0]
    ck = _radical_center(c1, c2)
    #cj = _rotation(ck, -math.pi / 2, o1)
    cj = rotate90(ck, o1, ccw=False)
    cj = Point(cj.real, cj.imag)
    ci = _symmetry(ck, cj)
    return cj, ci


def _inversion(circle: CircleLike, pt: complex, eps: float = EPSILON) -> Point:
    c, t = circle          # center and through point of the reference circle
    ry = abs(c - t)        # radius of reference circle
    d = abs(c - pt)        # distance from c to pt

    if d < eps:
        # Avoid division by zero: the inversion is undefined at the center
        raise ValueError("Inversion undefined at center: _inversion(circle, pt): pt == c")

    r = (ry * ry) / d  # inversion radius
    return c + point.polar(r, cmath.phase(pt - c) )

