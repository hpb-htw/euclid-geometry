from .mathtools import angle_normalize
import math

from .aux import EPSILON, is_zero
from .point import Point


from .shape import LineShape, CircleShape

from .line_fn import (LineShape, distance_l_p)
from .circle_fn import LineCircleRelation


        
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


# Circle <-> Circle

def intersection_cc(c1:CircleShape, c2:CircleShape, eps:float=EPSILON) -> list[Point]:
    ca, pa = c1
    cb, pb = c2
    ra = abs(ca - pa); rb = abs(cb - pb)
    
    dc = cb - ca
    dx, dy = (dc.re, dc.im)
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
    mx = ca.re + a*ux
    my = ca.im + a*uy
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
    
