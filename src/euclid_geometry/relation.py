from enum import Enum

from .point import Point


# Classify relation of geometric objects



class LineCircleRelation(Enum):
    DISJOIN = "DISJOIN"
    TANGENT = "TANGENT"
    SECANT = "SECANT"




# ------------------------------------------
# calculate relation of geometric objects
#####
# Line relation






def _on_segment(a:Point, b:Point, pt:Point, epsilon:float)-> bool:
    return (pt - a).modulus + (pt - b).modulus - (b - a).modulus <= epsilon




# Line-Line relation



def line_on_(a:Point, b:Point, pt:Point, epsilon:float)-> bool:
    return abs( (b - a) ^ (pt -a) ) < epsilon



