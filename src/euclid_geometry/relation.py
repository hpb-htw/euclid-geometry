from enum import Enum

from .point import Point, PointPosition
from .line import Line

from .aux import EPSILON

# Classify relation of geometric objects
class PointLineRelation(Enum):
    """

    """
    BEFORE = "BEFORE"
    AFTER = "AFTER"
    BETWEEN = "BETWEEN"


class LineCircleRelation(Enum):
    DISJOIN = "DISJOIN"
    TANGENT = "TANGENT"
    SECANT = "SECANT"


class LineLineRelation(Enum):
    IDENTICAL = "IDENTICAL"
    PARALLEL = "PARALLEL"
    INTERSECT = "INTERSECT"

# ------------------------------------------
# calculate relation of geometric objects
#####
# Line relation

def point_line_position(pt: Point, l:Line, eps:float=EPSILON):
    r"""check if a point is on a line.

    ![RelationPointLinePosition](../zzz-media/images/RelationPointLinePosition.png)

    ```pycon
    >>> from euclid_geometry import Point, Line
    >>> from euclid_geometry import PointPosition
    >>> pA = Point(-1, -1); pB = Point(2, 2)
    >>> lAB = Line(pA, pB)
    >>> pO = Point(1.5, 1.5)
    >>> point_line_position(pO, lAB) == PointPosition.ON
    True
    >>> pG = Point(0, 1)
    >>> point_line_position(pG, lAB) == PointPosition.OUT
    True
    >>> from manim_euclid import Blueprint, render_manim_image
    >>> def draw():
    ...     grid = Blueprint.make_axis([-1, 2], [-1, 2])
    ...     bp = Blueprint(grid, add_coordinates=False)
    ...     bp.draw_line(pA, pB)
    ...     bp.draw_labeled_points(
    ...         (pO, "O"), (pG, "G"), direction_deg=90
    ...     )
    ...     return bp.get_scene()
    >>> img = render_manim_image(draw, "RelationPointLinePosition")
    >>> img.exists()
    True
    >>>
    ```

    """
    a = l.pa; b = l.pb
    det = (b - a) ^(pt - a)
    return PointPosition.ON if det < eps else PointPosition.OUT


def point_segment_position(pt:Point, l:Line, eps:float=EPSILON):
    r"""check if a point is on the segment [a,b]

    ![RelationPointSegmentPosition](../zzz-media/images/RelationPointSegmentPosition.png)

    ```pycon
    >>> from euclid_geometry import Point, Line
    >>> from euclid_geometry import PointPosition
    >>> pA = Point(-1, 0); pB = Point(2, 2)
    >>> lAB = Line(pA, pB)
    >>> pC = Point(0.5, 1)
    >>> point_segment_position(pC, lAB) == PointPosition.ON
    True
    >>> pD = pA.shift_collinear_to(pB, -0.75)
    >>> point_segment_position(pD, lAB) == PointPosition.OUT
    True
    >>> pE = pA.shift_orthogonal_to(pB, 1)
    >>> point_segment_position(pE, lAB) == PointPosition.OUT
    True
    >>> from manim_euclid import Blueprint, render_manim_image, STYLE
    >>> import manim as mn
    >>> def draw():
    ...     grid = Blueprint.make_axis([-1, 2], [-1, 2])
    ...     bp = Blueprint(grid, add_coordinates=False)
    ...     bp.draw_line(*lAB.get(), k=0.5)
    ...     bp.draw_labeled_points(
    ...         (pA, "A"), (pB, "B"), (pC, "C"), (pE, "E"),
    ...         direction_deg=-90
    ...     )
    ...     dD = bp.draw_point(pD)
    ...     labelD = mn.MathTex(r"D \in (AB)", **STYLE.label.to_dict())
    ...     labelD.align_to(dD, mn.RIGHT*1.5 + mn.DOWN)
    ...     labelD2 = mn.MathTex(r"D \not\in [AB]", **STYLE.label.to_dict())
    ...     labelD2.move_to(dD.get_center() + mn.LEFT + mn.DOWN*.5 )
    ...     bp.get_scene().add(labelD)
    ...     bp.get_scene().add(labelD2)
    ...     return bp.get_scene()
    >>> img = render_manim_image(draw, "RelationPointSegmentPosition")
    >>> img.exists()
    True
    >>>
    ```


    Parameters
    ----------
    pt
        Point to be checked
    l
        line, which defines the segment
    eps
        numeric tolerance

    Returns
    -------
    PointRelation.OUT
        point is out of segment (but may be on the line)
    PointRelation.IN
        point is in the segment
    """
    if point_line_position(pt, l) == PointPosition.OUT:
        return PointPosition.OUT
    a = l.pa; b = l.pb
    is_on_segment = (pt - a).modulus + (pt - b).modulus - (b - a).modulus < eps
    return PointPosition.ON if is_on_segment else PointPosition.OUT

def _on_segment(a:Point, b:Point, pt:Point, epsilon:float)-> bool:
    return (pt - a).modulus + (pt - b).modulus - (b - a).modulus <= epsilon


def where_on_line(pt: Point, l:Line):
    pass


# Line-Line relation
def is_parallel(line1: "Line", line2: "Line", eps:float=EPSILON)-> bool:
    r"""

    ![LineIsParallel](../zzz-media/images/LineIsParallel.png)

    ```pycon
    >>> from euclid_geometry import Point, Line
    >>> from manim_euclid import Blueprint, render_manim_image
    >>> pA = Point(0, 0); pB = Point(4, 2)
    >>> lAB = Line(pA, pB)
    >>> pC = Point(1, 2); pD = Point(5, 4)
    >>> lCD = Line(pC, pD)
    >>> is_parallel(lAB, lCD)
    True
    >>> def draw():
    ...     grid = Blueprint.make_axis([0, 5], [0, 4])
    ...     bp = Blueprint(grid, add_coordinates=False)
    ...     bp.draw_line(pA, pB); bp.draw_line(pC, pD)
    ...     bp.draw_labeled_points(
    ...         (pA, "A"), (pB, "B"), (pC, "C"), (pD, "D"),
    ...         direction_deg=90
    ...      )
    ...     return bp.get_scene()
    >>> img = render_manim_image(draw, "LineIsParallel")
    >>> img.exists()
    True
    >>>
    ```

    Parameters
    ----------
    line1
    line2

    Returns
    -------

    """
    pa, pb = line1.get()
    pc, pd = line2.get()
    det = (pb - pa) ^ (pd - pc)
    return abs(det) < eps


def is_orthogonal(line1: Line, line2: Line, eps:float=EPSILON)-> bool:
    r"""

    ![LineIsOrthogonal](../zzz-media/images/LineIsOrthogonal.png)

    ```pycon
    >>> from euclid_geometry import Point, Line
    >>> from manim_euclid import Blueprint, render_manim_image
    >>> import math
    >>> pA = Point(0, 0); pB = Point(0, 4)
    >>> lAB = Line(pA, pB)
    >>> pC = Point(5, 4)
    >>> lBC = Line(pB, pC)
    >>> is_orthogonal(lAB, lBC) # doctest: +SKIP
    True
    >>> pCenter = Point(2.5, 0); angle = -math.pi / 6
    >>> lABp = pCenter.rotate(angle, lAB)
    >>> lBCp = pCenter.rotate(angle, lBC)
    >>> is_orthogonal(lABp, lBCp)
    True
    >>> def draw():
    ...     grid = Blueprint.make_axis([0, 5], [0, 4])
    ...     bp = Blueprint(grid, add_coordinates=False)
    ...     bp.draw_line(pA, pB); bp.draw_line(pC, pB); bp.draw_line(pA, pC)
    ...     bp.draw_labeled_points(
    ...         (pA, "A"), (pC, "C"), direction_deg=-45
    ...     )
    ...     bp.draw_labeled_points(
    ...         (pB, "B"), (pCenter, r"\text{r.Center}")
    ...     )
    ...     bp.draw_line(*lABp.get())
    ...     bp.draw_line(*lBCp.get())
    ...     return bp.get_scene()
    >>> img = render_manim_image(draw, "LineIsOrthogonal")
    >>> img.exists()
    True
    >>>
    ```

    Parameters
    ----------
    line1
    line2

    Returns
    -------

    """
    pA, pB = line1.get()
    pC, pD = line2.get()
    dot = (pB - pA) @ (pD - pC)
    return abs(dot) < eps


def line_line_position(l1:Line, l2:Line, epsilon:float=EPSILON):
    r"""

    ![RelationLineLinePosition](../zzz-media/images/RelationLineLinePosition.png)

    ```pycon
    >>> from euclid_geometry import Point, Line
    >>> from euclid_geometry.relation import LineLineRelation
    >>> from manim_euclid import Blueprint, render_manim_image
    >>> pA = Point(0, 0); pB = Point(3, 2)
    >>> lAB = Line(pA, pB)
    >>> pC = Point(0, 1); pD = Point(2, 2)
    >>> lCD = Line(pC, pD)
    >>> line_line_position(lAB, lCD) == LineLineRelation.INTERSECT
    True
    >>> pE = Point(0,-1); pF = Point(3,1)
    >>> lEF = Line(pE, pF)
    >>> line_line_position(lAB, lEF) == LineLineRelation.PARALLEL
    True
    >>> pG = Point(1, 2/3); pH = Point(2, 1 + 1/3)
    >>> lGH = Line(pG, pH)
    >>> line_line_position(lAB, lGH) == LineLineRelation.IDENTICAL
    True
    >>> def draw():
    ...     grid = Blueprint.make_axis([0, 3], [0, 2])
    ...     bp = Blueprint(grid, add_coordinates=False)
    ...     bp.draw_line(*lAB.get())
    ...     bp.draw_line(*lCD.get())
    ...     bp.draw_line(*lEF.get())
    ...     bp.draw_line(*lGH.get(), **{"stroke_color":"#FF0000"})
    ...     bp.draw_labeled_points(
    ...         (pA, "A"), (pB, "B"), (pC, "C"), (pD, "D"), (pE, "E"), (pF, "F"), (pG, "G"), (pH, "H"),
    ...         direction_deg=0
    ...     )
    ...     return bp.get_scene()
    >>> img = render_manim_image(draw, "RelationLineLinePosition")
    >>> img.exists()
    True
    >>>
    ```

    Parameters
    ----------
    l1
    l2
    epsilon

    Returns
    -------
    LineLineRelation.IDENTICAL
    LineLineRelation.PARALLEL
    LineLineRelation.INTERSECT
    """
    det = (l1.pb -l1.pa) ^ (l2.pb-l2.pa)
    if abs(det) < EPSILON:  #_is_parallel(l1.pa, l1.pb, l2.pa, l2.pb):
        if line_on_(l1.pa, l1.pb, l2.pa, epsilon):
            return LineLineRelation.IDENTICAL
        else:
            return LineLineRelation.PARALLEL
    else:
        return LineLineRelation.INTERSECT

def line_on_(a:Point, b:Point, pt:Point, epsilon:float)-> bool:
    return abs( (b - a) ^ (pt -a) ) < epsilon



