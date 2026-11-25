from .mathtools import angle_normalize
import math

from .aux import EPSILON, is_zero
from .point import Point


from .shape import (
    LineShape, LineLike, 
    CircleShape, CircleLike
)

from .line_fn import (LineShape, distance_l_p, projection_p_on_l)
from .circle_fn import LineCircleRelation

# Line <-> Line
def intersection_ll(l1:LineLike, l2:LineLike, esp:float=EPSILON) -> Point|None:
    a, b = l1
    c, d = l2
    x1, y1 = a.real, a.imag
    x2, y2 = b.real, b.imag
    x3, y3 = c.real, c.imag
    x4, y4 = d.real, d.imag

    # degenerate cases: a "line" reduced to a point
    la = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    lb = math.sqrt((x4 - x3) ** 2 + (y4 - y3) ** 2)
    if la < esp or lb < esp:
        return None
    
    # almost parallel
    det = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    if abs(det) < esp*la*lb: 
        return None

    # intersect at one point
    nx = (x1 * y2 - y1 * x2) * (x3 - x4) - (x1 - x2) * (x3 * y4 - y3 * x4)
    ny = (x1 * y2 - y1 * x2) * (y3 - y4) - (y1 - y2) * (x3 * y4 - y3 * x4)
    return Point(nx/det, ny/det)


        
# Line <-> Circle
def position_lc(line:LineShape, circle:CircleShape, eps:float=EPSILON) -> LineCircleRelation:
    r"""
    """
    r = abs(circle.pC - circle.pT)
    d = distance_l_p(line, circle.pC)
    if d > r + eps:
        return LineCircleRelation.DISJOIN
    if is_zero(d - r, eps):
        return LineCircleRelation.TANGENT
    return LineCircleRelation.SECANT

def intersection_lc(line:LineLike, circle:CircleLike, eps:float=EPSILON) -> list[Point]:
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
    zh = projection_p_on_l( (pa, pb), c)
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


# Circle <-> Circle

def intersection_cc(c1:CircleLike, c2:CircleLike, eps:float=EPSILON) -> list[Point]:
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
    
