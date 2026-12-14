from typing import Callable
from types import SimpleNamespace
# auxiliary
from .aux import DIGITS, EPSILON, TAU, ShapeError
# Tools
from . import mathtools

# Geometry
from .point import Point, PointPosition, point


from .shape import (
    LineShape, LineRelation, PointLineRelation, 
    CircleShape, LineCircleRelation, CircleRelation
)
from .line import Line
from .circle import Circle, circle




# Algebra
from .vector import Vector
from .matrix import Matrix
from .list_point import ListPoint

from .apollonius import Apollonius

from .intersection import (
    intersection_ll,
    position_lc, intersection_lc,
    intersection_cc
)





__all__ = [
    # Geometry core
    #    Point
    "Point",  "PointPosition", 
    "point",
    #    Line
    "Line",   "LineRelation", "PointLineRelation", 
    #    Circle
    "Circle", "LineCircleRelation",
    "circle",

    #     Apollonius
    "Apollonius",

    # intersection
    "intersection_ll",
    "position_lc",
    "intersection_lc",
    "intersection_cc",


    # Algebra
    "Vector", "Matrix", "ListPoint",

    # Tools
    "mathtools",
    # auxiliary
    "DIGITS", "EPSILON", "TAU", "ShapeError"
]

"""

```pycon
>>> from euclid_geometry import Point, Circle
>>> pA = Point(, ); pB = Point(, )
>>> lAB = Line(pA, pB)
>>> from manim_euclid import BlueprintImage, render_manim_image
>>> def draw():
...     axis = BlueprintImage.make_axis([],[])
...     bp = BlueprintImage(axis)
...     return bp.get_scene()
>>> img = render_manim_image(draw, "")
>>> img.exists()
TRUE
>>>
```
"""