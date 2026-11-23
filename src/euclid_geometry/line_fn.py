from typing import NamedTuple
from enum import Enum

from .mathtools import is_linear_
from .point import Point


class LineShape(NamedTuple):
    r"""
    represents an Interface for a type of line thought two points A and B
    """
    pA: Point
    pB: Point

class LineRelation(Enum):
    IDENTICAL = "IDENTICAL"
    PARALLEL = "PARALLEL"
    INTERSECT = "INTERSECT"


class PointLineRelation(Enum):
    """

    """
    BEFORE = "BEFORE"
    AFTER = "AFTER"
    BETWEEN = "BETWEEN"



def distance_l_p(l: LineShape, pt:Point):
    r"""
    calculates the distance from the projection of a point pt on line (a,b) 
    to the point itself.    
    """
    return abs(projection_p_on_l(l, pt) - pt)

def projection_p_on_l(l:LineShape, pt: Point):
    r"""
    calculate the projection of a point pt on a line (a,b)
    """
    if is_linear_(l.pA, l.pB, pt):
        return pt
    else:
        v = l.pA - l.pB
        z = ((pt - l.pA) @ v) / (v @ v)  # .. dot product
        return l.pA + z * v


