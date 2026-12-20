from typing import NamedTuple, Protocol, runtime_checkable
from enum import Enum

from .point import Point, PointSequence

r"""Because Python neither has a package-Scope like java nor supports forward-definition like C/C++,
this module provides a collection of `NamedTuple` to represent geometric shapes, which can be use
as type hints in a function/method signature. 
"""
   

class PointShape(NamedTuple):
    real: float
    imag: float
type PointLike = PointShape|complex|tuple[float,float]
"""A PointLike is an Object with `real` and `imag`, a complex, or a tuple of two `float`s
""" 

##############
# Line related
##############
class LineShape(NamedTuple):
    r"""
    represents a type Line thought two points A and B
    """
    pa: Point
    pb: Point
type LineLike = LineShape | tuple[Point,Point] | PointSequence
r"""A LineLike is an object with `pa:Point`, `pa:Point`, or a tuple/Sequence of two `Point`s
"""

class LineRelation(Enum):
    r"""
    represents a relation of two lines
    """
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

################
# Circle related
################
class CircleShape(NamedTuple):
    r"""Represents a type Circle with a center and a point through.
    The name Circle is reserved for the class Circle, which represents a geometric Circle.    
    """
    pc: Point
    pt: Point

type CircleLike = CircleShape|tuple[Point,Point]| PointSequence

class CircleRelation(Enum):
    IDENTICAL = "IDENTICAL"
    DISJOINT_EXT = "DISJOINT_EXT"
    TANGENT_EXT = "TANGENT_EXT"
    SECANT = "SECANT"
    TANGENT_INT = "TANGENT_INT"
    DISJOINT_INT = "DISJOINT_INT"
    CONCENTRIC = "CONCENTRIC"
    COINCIDENT ="COINCIDENT"

class LineCircleRelation(Enum):
    DISJOIN = "DISJOIN"
    TANGENT = "TANGENT"
    SECANT = "SECANT"



##################
# Triangle related
##################
class TriangleShape(NamedTuple):
    r"""
        represents a Triangle with 3 vertices A, B, C
    """
    pA: Point
    pB: Point
    pC: Point

type TriangleLike = TriangleShape|tuple[Point,Point,Point]| PointSequence


################
# Square related
################
class SquareShape(NamedTuple):
    r"""

    """
    pA:Point
    pB:Point

type SquareLike = SquareShape|tuple[Point,Point]| PointSequence
