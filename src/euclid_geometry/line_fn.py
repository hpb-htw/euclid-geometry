from enum import Enum

from .mathtools import is_linear_, barycenter
from .point import Point
from .shape import (LineShape, LineLike)



def distance_l_p(l:LineShape|tuple[Point,Point], pt:Point) -> float:
    r"""calculates the distance from the projection of a point pt on line (a,b) 
    to the point itself.    
    """
    return abs(projection_p_on_l(l, pt) - pt)

def projection_p_on_l(l:LineShape|tuple[Point,Point], pt: Point) -> Point:
    r"""calculate the projection of a point pt on a line (a,b)
    """
    pA, pB = l
    if is_linear_(pA, pB, pt):
        return pt
    else:
        v = pA - pB
        z = ((pt - pA) @ v) / (v @ v)  # .. dot product
        return pA + z * v

def report(l:LineLike, d:float, pt:Point|None=None) -> Point:
    r"""TODO: write doc!
    """
    za, zb = l
    length = abs(zb - za)
    t = d / length
    result = barycenter((za, 1- t), (zb, t))
    if pt is None:
        return Point(result)
    return Point(result + pt - za)
