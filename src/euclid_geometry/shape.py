from typing import NamedTuple
from enum import Enum

from .point import Point

r"""Because Python neither has a package-Scope like java nor supports forward-definition like C/C++,
this module provides a collection of `NamedTuple` to represent geometric shapes, which can be use
as type hints in a function/method signature. 
"""

class LineShape(NamedTuple):
    r"""
    represents a type Line thought two points A and B
    """
    pA: Point
    pB: Point

class LineRelation(Enum):
    IDENTICAL = "IDENTICAL"
    PARALLEL = "PARALLEL"
    INTERSECT = "INTERSECT"


class PointLineRelation(Enum):
    r"""
    represents a relation of a point and a segment
    """
    BEFORE = "BEFORE"
    AFTER = "AFTER"
    BETWEEN = "BETWEEN"



class CircleShape(NamedTuple):
    r"""Represents a type Circle with a center and a point through.
    The name Circle is reserved for the class Circle, which represents a geometric Circle.    
    """
    pC: Point
    pT: Point



class TriangleShape(NamedTuple):
    r"""
        represents a Triangle with 3 vertices A, B, C
    """
    pA: Point
    pB: Point
    pC: Point

class SquareShape(NamedTuple):
    r"""

    """
    pA:Point
    pB:Point