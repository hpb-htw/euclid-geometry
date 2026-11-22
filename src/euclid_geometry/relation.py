from enum import Enum

from .aux import EPSILON, is_zero
from .point import Point


# Classify relation of geometric objects


"""
class LineCircleRelation(Enum):
    DISJOIN = "DISJOIN"
    TANGENT = "TANGENT"
    SECANT = "SECANT"

def line_circle_position(line:"Line", circle:"Circle", eps:float=EPSILON)-> LineCircleRelation:
    r = circle.radius
    d = line.distance(circle.c)
    if d > r + eps:
        return LineCircleRelation.DISJOIN
    if is_zero(d - r, eps):
        return LineCircleRelation.TANGENT
    return LineCircleRelation.SECANT
"""



# ------------------------------------------
# calculate relation of geometric objects
#####
# Line relation






def _on_segment(a:Point, b:Point, pt:Point, epsilon:float)-> bool:
    return (pt - a).modulus + (pt - b).modulus - (b - a).modulus <= epsilon




# Line-Line relation



def line_on_(a:Point, b:Point, pt:Point, epsilon:float)-> bool:
    return abs( (b - a) ^ (pt -a) ) < epsilon



