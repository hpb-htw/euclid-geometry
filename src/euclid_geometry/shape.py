from typing import NamedTuple
from enum import Enum

from .point import Point

r"""Because Python neither has a package-Scope like java nor supports forward-definition like C/C++,
this module provides a collection of `NamedTuple` to represent geometric shapes, which can be use
as type hints in a function/method signature. 
"""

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
    r"""
    represents a relation of a point and a segment
    """
    BEFORE = "BEFORE"
    AFTER = "AFTER"
    BETWEEN = "BETWEEN"



class CircleShape(NamedTuple):
    r"""Represents a type Circle with a center and a point through.
    The name Circle is reserved for the Class Circle, which represents a geometric Circle.
    A Circle class with a constructor

    ```python
    # Module circle.py
    from .line import Line    # Circle needs Line to work properly
    class Circle:
        def __init__(center:Point, through:Point)
            pass

        def tangent_at(self, pt:Point) -> Line:
            pass

    # module line.py
    from .shape import CircleShape
    # Line does NOT need to know about Circle to work properly
    class Line:
        def apollonius(self) -> CircleShape:
            # TODO
            pass
    ```

    can use the `CircleShape` like this:

    ```python
    from .circle import Circle
    from .line import Line

    lAB = Line(...)
    points = lAB.apollonius()
    circle = Circle(*points)
    ```

    With this approach we can avoid circular dependencies:

    ```python
    # line.py
    from .circle import Circle

    # circle.py
    from .line import Line
    ```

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