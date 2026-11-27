# auxiliary
from .aux import DIGITS, EPSILON, TAU

# Geometry
from .point import Point, PointPosition, PointError
from .shape import (LineShape, LineRelation, PointLineRelation)
from .line import Line, LineError
from .circle import ( Circle) 
from .circle_fn import (LineCircleRelation, CircleRelation) # to be moved into .shape

# Algebra
from .vector import Vector
from .matrix import Matrix
from .list_point import ListPoint

from .apollonius import Apollonius

from .intersection import (
    position_lc, intersection_lc
)



# Tools
from . import mathtools

__all__ = [
    # Geometry core
    "Point",  "PointPosition", "PointError",
    "Line",   "LineRelation", "PointLineRelation", "LineError"
    "Circle", "LineCircleRelation",
    "Apollonius",

    # intersection
    "position_lc",
    "intersection_lc",

    # Algebra
    "Vector", "Matrix", "ListPoint",

    # Tools
    "mathtools",
    # auxiliary
    "DIGITS", "EPSILON", "TAU"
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