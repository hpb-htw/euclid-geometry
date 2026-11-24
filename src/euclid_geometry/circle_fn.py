from enum import Enum

from .point import Point
from .shape import CircleShape

class CircleRelation(Enum):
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


def _antipode(c:complex, pt:complex) -> complex:
    return 2*c - pt


def radius(c:Point, radius:float) -> CircleShape:
    return CircleShape(c, c + Point(radius, 0))
