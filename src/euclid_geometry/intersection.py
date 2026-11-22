from enum import Enum

from .point import Point
from .line import Line
from .circle import Circle
from .aux import EPSILON, is_zero

# Line <-> Circle
def intersection_lc(l:Line, c:Circle) -> tuple[Point, ...]|None:
    return ( Point(0,0), )



        
