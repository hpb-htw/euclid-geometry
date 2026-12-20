import math

from enum import Enum

from .aux import EPSILON
from .mathtools import is_linear_, barycenter
from .point import Point, _homothety, _symmetry
from .shape import (LineShape, LineLike)

def _distance_l_p(l:LineLike, pt:Point) -> float:
    r"""calculates the distance from the projection of a point pt on line (a,b) 
    to the point itself.    
    """
    return abs(_projection_p_on_l(l, pt) - pt)

def _projection_p_on_l(l:LineLike, pt: Point) -> Point:
    r"""calculate the projection of a point pt on a line (a,b)
    """
    pA, pB = l
    if is_linear_(pA, pB, pt):
        return pt
    else:
        v = pA - pB
        z = ((pt - pA) @ v) / (v @ v)  # .. dot product
        return pA + z * v

def ll_from(p:Point, l:LineLike) -> Point:
    a, b = l
    return p + b - a

def ortho_from(p, l:LineLike) -> Point:
    a, b = l
    return p + (b - a) * Point(0, 1)


def _projection_parallel(base:LineLike, l:LineLike, pt:Point) -> Point:
    pa, pb = base
    pc, pd = l
    if is_linear_(pa, pb, pt): return pt
    m = ll_from(pt, (pc, pd) )
    return _intersection_ll((pt, m), (pa, pb))  # ty: ignore[invalid-explicit-return]


def _report(l:LineLike, d:float, pt:Point|None=None) -> Point:
    r"""TODO: write doc!
    """
    za, zb = l
    length = abs(zb - za)
    t = d / length
    result = barycenter((za, 1- t), (zb, t))
    if pt is None:
        return Point(result)
    return Point(result + pt - za)


def _intersection_ll(l1:LineLike, l2:LineLike, esp:float=EPSILON) -> Point|None:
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

def _affinity( l1:LineLike, l2:LineLike, k:float, pt:Point ) -> Point:
    p = _projection_parallel(l1, l2, pt)
    return _homothety(p, k, pt)



def _symmetry_axial(l:LineLike, pt:Point) -> Point:
    pa, pb = l
    p = _projection_p_on_l( (pa, pb), pt)
    return _symmetry(p, pt)
