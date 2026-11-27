import math
from enum import Enum
from random import random
from typing import Protocol, Sequence, overload
from collections.abc import Iterable

from .aux import EPSILON, INV_PHI, TAU, signum
from .point import Point, PointPosition, PointSequence, _translation
from .point_fn import rotate90

from . import circle_fn as circle

from .shape import (
    LineShape, LineLike, LineRelation, PointLineRelation,
    CircleShape, 
    TriangleShape, 
    SquareShape
)
from .intersection import(
    intersection_ll,
    intersection_lc,
    intersection_cc
)

from .line_fn import (
    distance_l_p, report, projection_p_on_l, projection_parallel, _affinity, _symmetry_axial
)

from .vector import Vector
from .mathtools import (angle_normalize, get_angle_normalize, 
    barycenter, 
    is_linear_)


class Line:
    def __init__(self, pa: Point, pb: Point):
        r"""
        create new line object with 2 points pa and pb.
        [tkz-elements:12.1]
        To define a line passing through two point, use the following:

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pa = Point(1, 1); pb = Point(5, 4)
        >>> lAB = Line(pa, pb)
        >>>
        ```

        This creates a line object `lAB` representing

        * the infinite line passing through points `pa` and `pb`,
        * the segment [ab], which is used to compute properties such as the midpoint or direction.

        Properties of a line:

        ![LineConstructor](../zzz-media/images/LineConstructor.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> from manim_euclid import (Blueprint, BlueprintImg, render_manim_image, LabelPosition as LP)
        >>> pa = Point(1, 1); pb = Point(4, 3)
        >>> lAB = Line(pa, pb)
        >>> pM = lAB.mid                # Midpoint
        >>> pw = lAB.west               # west point
        >>> pe = lAB.east               # east point
        >>> pn = lAB.north_pa           # north of pa
        >>> ps = lAB.south_pb           # south of pb
        >>> slope = lAB.slope           # slope
        >>> length = lAB.length          # length of segment [ab]
        >>> axis = Blueprint.make_axis([-3, 8],[-3,7])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_line((pa, pb))
        ...         self.draw_labeled_points(
        ...             [(pa,"a", LP(dir=0)), (pb, "b", LP(dir=0)), (pM, r"\text{mid}", LP(dir=0)),
        ...             (pe, r"\text{east}", LP(dir=0)), (pw, r"\text{west}", LP(dir=0))
        ...             ]
        ...         )
        ...         self.draw_labeled_points(
        ...             [(pn, r"\text{north\_pa}"), (ps, r"\text{south\_pb}")]
        ...         )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineConstructor")
        >>> result.exists()
        True
        >>>
        ```

        Parameters
        ----------
        pa
        pb
        """
        pi_halb = math.pi / 2
        self._mid = (pa + pb) / 2
        self._north_pa = pa.rotate( pi_halb, pb)
        self._south_pa = pa.rotate(-pi_halb, pb)
        self._north_pb = pb.rotate(-pi_halb, pa)
        self._south_pb = pb.rotate( pi_halb, pa)
        self._west = pa.rotate( pi_halb, self._north_pa)
        self._east = pb.rotate( pi_halb, self._south_pb)
        self._vec = Vector(pa, pb)
        self._slope = angle_normalize(self._vec.z.argument)
        self._length = self._vec.norm
        self._pa = pa
        self._pb = pb

    @property
    def type(self):
        return "line"

    @property
    def mid(self) -> Point:
        return self._mid

    @property
    def north_pa(self) -> Point:
        return self._north_pa

    @property
    def south_pa(self) -> Point:
        return self._south_pa

    @property
    def north_pb(self) -> Point:
        return self._north_pb

    @property
    def south_pb(self) -> Point:
        return self._south_pb

    @property
    def west(self) -> Point:
        return self._west

    @property
    def east(self) -> Point:
        return self._east

    @property
    def vec(self) -> Vector:
        return self._vec

    @property
    def length(self) -> float:
        return self._length

    @property
    def slope(self)-> float:
        return self._slope

    @property
    def pA(self) -> Point:
        return self._pa

    @property
    def pB(self) -> Point:
        return self._pb

    # -----------------------
    # <PointSequence interface>
    def __getitem__(self, index: int) -> Point:
        if index == 0: return self.pA
        if index == 1: return self.pB
        raise IndexError("Index must be 0 or 1")

    def __len__(self) -> int:
        return 2
    
    def affine(self, f, name:str, similar:bool, degenerate:bool) -> "Line":
        return Line( f(self.pA), f(self.pB) )
    # </PointSequence interface>


    # Lua compatible, may be removed later
    def get(self) -> tuple[Point, Point]:
        return self.pA, self.pB

    def distance(self, pt:Point) -> float:
        r"""
        This method gives the distance from a point to a straight line.

        ```pycon
        >>> from euclid_geometry import Point
        >>> pA = Point(0, 0); pB = Point(4, 3); pC = Point(1, 5)
        >>> lAB = Line(pA, pB)
        >>> d = lAB.distance(pC)
        >>> print(d)
        3.4
        >>>
        #TODO: make image after implement projection
        ```

        Parameters
        ----------
        pt

        Returns
        -------

        """
        return distance_l_p((self.pA, self.pB), pt)
    pass

    def side_line(self, pt:Point)-> int:
        r"""
        Checks side of a point in relation with line.

        ![LineSideLine](../zzz-media/images/LineSideLine.png)

        Usage:

        ![LineSideLine](../zzz-media/images/LineSideLine.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> from manim_euclid import (Blueprint, BlueprintImg, render_manim_image, LabelPosition as LP)
        >>> pA = Point(2,1); pB = Point(4, 3)
        >>> lAB = Line(pA, pB)
        >>> pointOn = Point(3, 2); point_left = Point(2,4); point_right = Point(4,1.5)
        >>> lAB.side_line(pointOn)
        0
        >>> lAB.side_line(point_left)
        1
        >>> lAB.side_line(point_right)
        -1
        >>> axis = Blueprint.make_axis([0, 5], [0, 5])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_line((pA, pB))
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B"), (pointOn, r"0\; \text{on}"),
        ...             (point_left, r"1\; \text{left}")]
        ...         )
        ...         self.draw_labeled_points(
        ...             [(point_right, r"-1\; \text{right}", LP(r=1))]
        ...         )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineSideLine")
        >>> result.exists()
        True
        >>>
        ```


        Parameters
        ----------
        pt
            Point to check

        Returns
        -------
        0 : int
            Point on line
        1 : int
            Point on right side of vector (pa,pb)
        -1 : int
            Point on left side of vector (pa,pb)
        """
        det = (self.pA - self.pB) ^ (self.pA - pt)
        if abs(det) < EPSILON: return 0
        return 1 if (det > 0) else -1

    def position(self, pt: Point, eps: float = EPSILON)-> PointPosition:
        r"""check if a point is on a line.

        ![RelationPointLinePosition](../zzz-media/images/RelationPointLinePosition.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> from euclid_geometry import PointPosition
        >>> pA = Point(-1, -1); pB = Point(2, 2)
        >>> lAB = Line(pA, pB)
        >>> pO = Point(1.5, 1.5)
        >>> assert lAB.position(pO) == PointPosition.ON
        >>> pG = Point(0, 1)
        >>> assert lAB.position(pG) == PointPosition.OUT
        >>> from manim_euclid import Blueprint, BlueprintImg, render_manim_image
        >>> axis = Blueprint.make_axis([-1, 2], [-1, 2])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_line((pA, pB))
        ...         self.draw_labeled_points(
        ...             [(pO, "O"), (pG, "G")]
        ...         )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "RelationPointLinePosition")
        >>> result.exists()
        True
        >>>
        ```

        """
        a = self.pA; b = self.pB
        det = (b - a) ^ (pt - a)
        return PointPosition.ON if abs(det) < eps else PointPosition.OUT

    def segment_position(self, pt: Point, eps: float = EPSILON)-> PointPosition:
        r"""check if a point is on the segment [a,b]

        ![RelationPointSegmentPosition](../zzz-media/images/RelationPointSegmentPosition.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> from euclid_geometry import PointPosition
        >>> pA = Point(-1, 0); pB = Point(2, 2)
        >>> lAB = Line(pA, pB)
        >>> pC = Point(0.5, 1)
        >>> assert lAB.segment_position(pC) == PointPosition.ON
        >>> pD = pA.shift_collinear_to(pB, -0.75)
        >>> assert lAB.segment_position(pD) == PointPosition.OUT
        >>> pE = pA.shift_orthogonal_to(pB, 1)
        >>> assert lAB.segment_position(pE) == PointPosition.OUT
        >>> from manim_euclid import Blueprint, BlueprintImg, render_manim_image, STYLE
        >>> import manim as mn
        >>> axis = Blueprint.make_axis([-1, 2], [-1, 2])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_line(lAB.get(), k=0.5)
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B"), (pC, "C"), (pE, "E")]
        ...         )
        ...         dD = self.draw_point(pD)
        ...         labelD = mn.MathTex(r"D \in (AB)", **STYLE.label.to_dict())
        ...         labelD.align_to(dD, mn.RIGHT*1.5 + mn.DOWN)
        ...         labelD2 = mn.MathTex(r"D \not\in [AB]", **STYLE.label.to_dict())
        ...         labelD2.move_to(dD.get_center() + mn.LEFT + mn.DOWN*.5 )
        ...         self.add(labelD)
        ...         self.add(labelD2)
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "RelationPointSegmentPosition")
        >>> result.exists()
        True
        >>>
        ```

        Parameters
        ----------
        pt
            Point to be checked
        eps
            numeric tolerance

        Returns
        -------
        PointRelation.OUT
            point is out of segment (but may be on the line)
        PointRelation.IN
            point is in the segment
        """
        if self.position(pt) == PointPosition.OUT:
            return PointPosition.OUT
        a = self.pA; b = self.pB
        is_on_segment = (pt - a).modulus + (pt - b).modulus - (b - a).modulus < eps
        return PointPosition.ON if is_on_segment else PointPosition.OUT

    def where_on_line(self, pt:Point, epsilon:float=EPSILON)-> PointLineRelation|None:
        r"""
        ![LineWhereOnLine](../zzz-media/images/LineWhereOnLine.png)

        ```pycon
        >>> from euclid_geometry import Point, Line, PointLineRelation
        >>> pA = Point(5, 6); pB = Point(11,3)
        >>> lAB = Line(pA, pB)
        >>> pC = Point(9, 4); pD = Point(3, 7); pE = Point(13, 2); pF = Point(4,3)
        >>> assert lAB.where_on_line(pC) == PointLineRelation.BETWEEN
        >>> assert lAB.where_on_line(pD) == PointLineRelation.BEFORE
        >>> assert lAB.where_on_line(pE) == PointLineRelation.AFTER
        >>> assert lAB.where_on_line(pF) is None
        >>> from manim_euclid import Blueprint, BlueprintImg, render_manim_image
        >>> axis = Blueprint.make_axis([2, 13], [1,8])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_line((pA, pB))
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B"), (pC, "C"), (pD, "D"), (pE, "E"), (pF, "F")]
        ...         )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineWhereOnLine")
        >>> result.exists()
        True
        >>>
        ```

        Parameters
        ----------
        pt
        epsilon

        Returns
        -------

        """
        if self.position(pt, epsilon) != PointPosition.ON:
            return None
        t = self._abscissa(pt, epsilon)
        if t < -epsilon    : return PointLineRelation.BEFORE
        if t > 1 + epsilon : return PointLineRelation.AFTER
        return PointLineRelation.BETWEEN

    def _abscissa(self, pt:Point, epsilon:float=EPSILON)-> float:
        """
        Parameter of orthogonal projection of pt on the oriented line pa->pb
        -- t < 0 : before pa ; 0..1 : between ; t > 1 : after pb
        Parameters
        ----------
        pt
        epsilon

        Returns
        -------
        t < 0:
            pt before pa
        [0,1]:
            pt between pa and pb
        t > 1:
            pt after pb
        """
        a, b = self.get()
        u = b - a
        uu = (u @ u) # dot product
        if uu <= epsilon*epsilon:
            raise LineError(Line._abscissa, "the line is degenerate (its two points are identical)")
        return ((pt - a) @ u ) / uu

    def is_parallel(self, line2: "Line", eps:float=EPSILON) -> bool:
        r"""

        ![LineIsParallel](../zzz-media/images/LineIsParallel.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> from manim_euclid import Blueprint, BlueprintImg, render_manim_image
        >>> pA = Point(0, 0); pB = Point(4, 2)
        >>> lAB = Line(pA, pB)
        >>> pC = Point(1, 2); pD = Point(5, 4)
        >>> lCD = Line(pC, pD)
        >>> assert lAB.is_parallel(lCD)
        >>> axis = Blueprint.make_axis([0, 5], [0, 4])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_line((pA, pB)); self.draw_line((pC, pD))
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")]
        ...         )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineIsParallel")
        >>> result.exists()
        True
        >>>
        ```

        Parameters
        ----------
        line2
        eps

        Returns
        -------
        True
        False
        """
        pa, pb = self.get()
        pc, pd = line2.get()
        det = (pb - pa) ^ (pd - pc)
        return abs(det) < eps

    def is_orthogonal(self, line2: "Line", eps: float = EPSILON) -> bool:
        r"""

        ![LineIsOrthogonal](../zzz-media/images/LineIsOrthogonal.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> from manim_euclid import Blueprint, BlueprintImg, render_manim_image
        >>> import math
        >>> pA = Point(0, 0); pB = Point(0, 4)
        >>> lAB = Line(pA, pB)
        >>> pC = Point(5, 4)
        >>> lBC = Line(pB, pC)
        >>> assert lAB.is_orthogonal(lBC)
        >>> pCenter = Point(2.5, 0); angle = -math.pi / 6
        >>> lABp = pCenter.rotate(angle, lAB)
        >>> lBCp = pCenter.rotate(angle, lBC)
        >>> assert lABp.is_orthogonal(lBCp)
        >>> axis = Blueprint.make_axis([0, 5], [0, 4])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_line((pA, pB)); self.draw_line((pC, pB)); self.draw_line((pA, pC))
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pC, "C")]
        ...         )
        ...         self.draw_labeled_points(
        ...             [(pB, "B"), (pCenter, r"\text{r.Center}")]
        ...         )
        ...         self.draw_line(lABp.get())
        ...         self.draw_line(lBCp.get())
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineIsOrthogonal")
        >>> result.exists()
        True
        >>>
        ```

        Parameters
        ----------
        line2

        Returns
        -------
        True
        False
        """
        pA, pB = self.get()
        pC, pD = line2.get()
        dot = (pB - pA) @ (pD - pC)
        return abs(dot) < eps

    def relation(self, l2: "Line", epsilon: float = EPSILON):
        r"""

        ![RelationLineLinePosition](../zzz-media/images/RelationLineLinePosition.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> from euclid_geometry import LineRelation
        >>> from manim_euclid import Blueprint, BlueprintImg, render_manim_image
        >>> pA = Point(0, 0); pB = Point(3, 2)
        >>> lAB = Line(pA, pB)
        >>> pC = Point(0, 1); pD = Point(2, 2)
        >>> lCD = Line(pC, pD)
        >>> assert lAB.relation(lCD) == LineRelation.INTERSECT
        >>> pE = Point(0,-1); pF = Point(3,1)
        >>> lEF = Line(pE, pF)
        >>> assert lAB.relation(lEF) == LineRelation.PARALLEL
        >>> pG = Point(1, 2/3); pH = Point(2, 1 + 1/3)
        >>> lGH = Line(pG, pH)
        >>> assert lAB.relation(lGH) == LineRelation.IDENTICAL
        >>> axis = Blueprint.make_axis([0, 3], [0, 2])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_line(lAB.get())
        ...         self.draw_line(lCD.get())
        ...         self.draw_line(lEF.get())
        ...         self.draw_line(lGH.get(), **{"stroke_color":"#FF0000"})
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B"), (pC, "C"), 
        ...             (pD, "D"), (pE, "E"), (pF, "F"), 
        ...             (pG, "G"), (pH, "H")]
        ...         )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "RelationLineLinePosition")
        >>> result.exists()
        True
        >>>
        ```

        Parameters
        ----------
        l2
        epsilon

        Returns
        -------
        LineRelation.IDENTICAL
        LineRelation.PARALLEL
        LineRelation.INTERSECT
        """
        det = (self.pB - self.pA) ^ (l2.pB - l2.pA) # parallel of identical
        if abs(det) < EPSILON:
            line_on = (self.pB - self.pA) ^ (l2.pA - self.pA) # check if l2.pa is on self.
            if abs(line_on) < epsilon:
                return LineRelation.IDENTICAL
            else:
                return LineRelation.PARALLEL
        else:
            return LineRelation.INTERSECT

    def report(self, r:float, pt:Point|None=None)-> Point:
        r"""
        [tkz-elements:12.7.2]
        This method constructs and returns a point located at a given distance r from a reference point
        along the direction of the line.

        It generalizes the idea of “reporting a length” on a line segment. Depending on whether a reference point is
        specified, the method either measures from the first endpoint of the line or from a user-defined origin.

        ![LineReport](../zzz-media/images/LineReport.png)

        ```pycon
        >>> from euclid_geometry import Line, Point
        >>> pA = Point(0, 0); pB = Point(4, 3)
        >>> lAB =  Line(pA, pB)
        >>> pM = Point(0, 2)
        >>> pN = lAB.report(2.5, pM)
        >>> pO = lAB.report(2.5)
        >>> pP = lAB.report(-lAB.length/3, pM)
        >>> from manim_euclid import Blueprint, BlueprintImg, render_manim_image
        >>> axis = Blueprint.make_axis([-1, 4],[0, 4])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_line((pA, pB)); self.draw_line((pP, pN))
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B"), (pM, "M"), (pN, "N"), (pP, "P"), (pO, "O")]
        ...         )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineReport")
        >>> result.exists()
        True
        >>>
        ```

        Parameters
        ----------
        r
        pt

        Returns
        -------

        """
        if abs(self.length) < EPSILON:
            raise LineError(Line.report, "the line is degenerate (its two points are identical)")
        t = r / self.length
        result = barycenter( (self.pA, 1 - t), (self.pB, t) )
        if pt :
            return Point(result + pt - self.pA)
        return Point(result)

    def barycenter(self, ka:float, kb:float)-> Point:
        r"""
        [tkz-elements:12.7.3]
        This method returns the barycenter of the two points that define the line, weighted by the coefficients ka and kb.
        Geometrically, the barycenter lies on the line segment [𝐴𝐵] (or its extension) and divides it internally or
        externally, depending on the sign and ratio of the coefficients.

        ![LineBarycenter](../zzz-media/images/LineBarycenter.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(0, -1); pB = Point(4, 2)
        >>> lAB = Line(pA, pB)
        >>> pG = lAB.barycenter(1, 2)
        >>> from manim_euclid import Blueprint, BlueprintImg, render_manim_image
        >>> axis = Blueprint.make_axis([0, 4], [-1, 2])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_line((pA, pB))
        ...         self.draw_labeled_points( [(pA, "A"), (pB, "B"), (pG, "G")] )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineBarycenter")
        >>> result.exists()
        True
        >>>
        ```

        Parameters
        ----------
        ka
        kb

        Returns
        -------

        """
        return Point( barycenter((self.pA, ka), (self.pB, kb)) )

    def point(self, r:float)-> Point:
        r"""
        [tkz-elements:12.7.4]
        This method is very useful: it allows you to place a point on the line, based on a real parameter r.

        * If r = 0, the result is the point pa.
        * If r = 1, the result is the point pb.
        * If r = 0.5, the result is the midpoint of the segment [AB].
        * Any value of r is allowed: a negative value places the point before pa, a value greater than 1 places it
            beyond pb.

        ![LinePoint](../zzz-media/images/LinePoint.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(-1, -1); pB = Point(1, 1)
        >>> lAB = Line(pA, pB)
        >>> pI = lAB.point(0.75); pJ = lAB.point(1.25)
        >>> from manim_euclid import Blueprint, BlueprintImg, render_manim_image
        >>> axis = Blueprint.make_axis([-1,2], [-1, 2])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_line((pA, pB), k=0.4)
        ...         self.draw_labeled_points( [(pA, "A"), (pB, "B"), (pI, "I"), (pJ, "J")] )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "LinePoint")
        >>> result.exists()
        True
        >>>
        ```


        Parameters
        ----------
        r

        Returns
        -------

        """
        return Point( barycenter((self.pA, 1 - r),(self.pB, r)) )

    def harmonic_int(self, pt:Point)-> Point:
        r"""
        [tkz-elements:12.7.6]
        Given a point on the line but located outside the segment $[AB]$, this method returns a point on the segment
        that maintains a harmonic ratio.

        Let $AB$ be a line, and let $D$ be a point such that $D \in (AB)$ but $D \not\in [AB]$.
        The method returns a point $C \in [AB]$ such that:

        \[
        \frac{AC}{BC} = \frac{AD}{BD}
        \]

        This construction is particularly useful in projective geometry and when working with harmonic divisions.

        ![LineHarmonicInt](../zzz-media/images/LineHarmonicInt.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(0,0); pB = Point(6,0)
        >>> lAB = Line(pA, pB)
        >>> pD = Point(8, 0)
        >>> pC = lAB.harmonic_int(pD)
        >>> from manim_euclid import Blueprint, BlueprintImg, render_manim_image
        >>> axis = Blueprint.make_axis([0, 8], [0,1])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_line((pA,pB), k=(0.2,0.6))
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")]
        ...         )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineHarmonicInt")
        >>> result.exists()
        True
        >>>
        ```


        Parameters
        ----------
        pt

        Returns
        -------

        """
        return div_harmonic_int_(*self.get(), pt)

    def harmonic_ext(self, pt:Point)-> Point:
        r"""[tkz-elements:12.7.7]
        This method returns a point located outside the segment $[AB]$ that satisfies a harmonic relation with a given
        point on the segment.

        Let $AB$ be a line segment, and let $C$ be a point on $[AB]$ (but not its midpoint). The method returns a point $D$
        lying on the line $(AB)$ but outside the segment $[AB]$, such that:

        \[
            \frac{AC}{BC} = \frac{AD}{BD}
        \]

        This is the inverse of the operation performed by the method `harmonic_int(pt)`.

        ![LineHarmonicExt](../zzz-media/images/LineHarmonicExt.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(0,0); pB = Point(6,0)
        >>> lAB = Line(pA, pB)
        >>> pD = Point(5, 0)
        >>> pC = lAB.harmonic_ext(pD)
        >>> from manim_euclid import Blueprint, BlueprintImg, render_manim_image
        >>> axis = Blueprint.make_axis([0, 8], [0,1])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_line((pA,pB), k=(0.2,0.6))
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")]
        ...         )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineHarmonicExt")
        >>> result.exists()
        True
        >>>
        ```


        Parameters
        ----------
        pt

        Returns
        -------

        """
        return div_harmonic_ext_(*self.get(), pt)

    def harmonic_both(self, k:float)-> tuple[Point,Point]:
        r"""

        ![LineHarmonicBoth](../zzz-media/images/LineHarmonicBoth.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(0,0); pB = Point(6,0)
        >>> lAB = Line(pA, pB)
        >>> pC, pD = lAB.harmonic_both(5)
        >>> from manim_euclid import Blueprint, BlueprintImg, render_manim_image
        >>> axis = Blueprint.make_axis([0, 8], [0,1])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_line((pA,pB), k=(0.2,0.6))
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")]
        ...         )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineHarmonicBoth")
        >>> result.exists()
        True
        >>>
        ```

        Parameters
        ----------
        k

        Returns
        -------

        """
        pa,pb = self.get()
        return Point(barycenter((pa, 1),(pb, k))), Point(barycenter((pa, 1),(pb, -k)))

    def gold_ratio(self)-> Point:
        r"""[tkz-elements:12.7.10]
        This method returns a point 𝐶 on the segment $[AB]$ that divides it according to the golden ratio $\varphi$:

        \[
            \frac{AC}{CB} = \varphi = \frac{1+\sqrt{5}}{2} \approx 1.618
        \]

        ![LineGoldRatio](../zzz-media/images/LineGoldRatio.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(0,0); pB = Point(6,0)
        >>> lAB = Line(pA, pB)
        >>> pC = lAB.gold_ratio()
        >>> from manim_euclid import Blueprint, BlueprintImg, render_manim_image
        >>> axis = Blueprint.make_axis([0, 6], [0,1])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_line((pA,pB))
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B"), (pC, "C")]
        ...         )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineGoldRatio")
        >>> result.exists()
        True
        >>>
        ```


        Returns
        -------

        """
        return self.pA + (self.pB - self.pA) * INV_PHI

    def normalize(self)-> Point:
        r"""
        Normalize line (point at one unit distance) from pa

        ![LineNormalize](../zzz-media/images/LineNormalize.png)

        ```pycon
        >>> from euclid_geometry import Point, Line, TAU
        >>> pA = Point(1, 1)
        >>> pB = Point(5, 4)
        >>> lAB = Line(pA, pB)
        >>> pC = lAB.normalize(); pD = lAB.normalize_inv()
        >>> parts = 16; roundsAboutA = []; roundsAboutB = []
        >>> for i in range(parts):
        ...     angle = (i+1) * TAU/parts
        ...     roundsAboutA.append( pA.rotate(angle, pC) )
        ...     roundsAboutB.append( pB.rotate(angle, pD) )
        ...
        >>> from manim_euclid import Blueprint, BlueprintImg, render_manim_image
        >>> axis = Blueprint.make_axis([0, 5], [0, 4])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_line((pA, pB))
        ...         self.draw_points(roundsAboutA); self.draw_points(roundsAboutB)
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")]
        ...         )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineNormalize")
        >>> result.exists()
        True
        >>>
        ```
        """
        return self.pA + (self.pB - self.pA) / self.length

    def normalize_inv(self)-> Point:
        """S. `normalize_inv`"""
        return self.pB + (self.pA - self.pB) / self.length

    def r_collinear_at(self, pt:Point, ratio:float=1)-> Point:
        r"""

        ![LineRCollinear](../zzz-media/images/LineRCollinear.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(0,0); pB = Point(4, 0); pC = Point(1, 3)
        >>> lAB = Line(pA, pB)
        >>> pD = lAB.r_collinear_at(pC, 0.5)
        >>> pE = lAB.r_collinear_at(pC)
        >>> pF = lAB.l_collinear_at(pC, -3)
        >>> from manim_euclid import Blueprint, BlueprintImg, render_manim_image
        >>> axis = Blueprint.make_axis([-2, 4], [0, 3])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_line((pA, pB))
        ...         self.draw_line((pE, pF))
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B"), (pC, "C"), (pD, "D"), (pE, "E"), (pF, "F")]
        ...         )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineRCollinear")
        >>> result.exists()
        True
        >>>
        ```

        Parameters
        ----------
        pt
        ratio

        Returns
        -------

        """
        return pt + ratio*(self.pB - self.pA)

    def l_collinear_at(self, pt:Point, length:float)-> Point:
        r""" S `r_collinear_at`

        Parameters
        ----------
        pt
        length

        Returns
        -------

        """
        ratio = length/self.length
        return self.r_collinear_at(pt, ratio)

    def r_orthogonal_at(self, pt:Point, ratio:float=1)-> Point:
        r"""

        ![LineROrthogonalAt](../zzz-media/images/LineROrthogonalAt.png)

        ```pycon
        >>> pA = Point(0, 0); pB = Point(2, 0); pC = Point(1, 1)
        >>> lAB = Line(pA, pB)
        >>> pD = lAB.r_orthogonal_at(pC, 0.5)
        >>> pE = lAB.r_orthogonal_at(pC)
        >>> pF = lAB.l_orthogonal_at(pC, -3)
        >>> axis = Blueprint.make_axis([0, 2], [-3, 3])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_labeled_points(
        ...             [(pA, "A", LP(dir=90)), (pB, "B", LP(dir=90)), (pC, "C", LP(dir=0,a=mn.DL))]
        ...         )
        ...         self.draw_line((pA, pB))
        ...         emph = {"stroke_color":mn.RED}
        ...         # ratio is 0.5 of the length of AB
        ...         self.draw_segment((pC, pD), animation=mn.Create, **emph)
        ...         self.draw_labeled_point(
        ...             (pD, r"\overline{CD} = 0.5 \overline{AB}", LP(r=0.5,dir=0,a=mn.DL))
        ...         )
        ...         # ratio is default = 1 times length of AB
        ...         self.draw_segment((pC, pE), animation=mn.Create, **emph)
        ...         self.draw_labeled_point(
        ...             (pE, r"\overline{CE} = \overline{AB}", LP(r=0.5,dir=0,a=mn.DL))
        ...         )
        ...         # length is -3
        ...         self.draw_segment((pC, pF), animation=mn.Create, **emph)
        ...         self.draw_labeled_point(
        ...             (pF, r"\overline{CF} =3", LP(r=0.5,dir=0,a=mn.DL))
        ...         )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineROrthogonalAt")
        >>> result.is_file()
        True
        >>>
        ```

        Parameters
        ----------
        pt
        ratio

        Returns
        -------

        """
        return orthogonal_at_(self.pA, self.pB, pt, ratio)


    def l_orthogonal_at(self, pt:Point, length:float)-> Point:
        r"""
        S: `r_orthogonal_at`

        Parameters
        ----------
        pt
        length

        Returns
        -------

        """
        ratio = length / self.length
        return orthogonal_at_(self.pA, self.pB, pt, ratio)

    def random(self)-> Point:
        r"""
        [tkz-elements:12.7.14] returns a point belonging to the segment.

        Returns
        -------

        """
        return self.point(random())

    def ll_from(self, pt:Point)-> "Line":
        r"""
        Alias: parallel_from

        ![LineLlFrom](../zzz-media/images/LineLlFrom.png)

        ```pycon
        >>> pA = Point(1, 1); pB = Point(2, 2)
        >>> lAB = Line(pA, pB)
        >>> pC = lAB.north_pa; pD = lAB.south_pa
        >>> lCD = Line(pC, pD)
        >>> lBE = lCD.parallel_from(pB)
        >>> _, pE = lBE.get()
        >>> assert lCD.is_parallel(lBE)
        >>> axis = Blueprint.make_axis([0, 4], [-1, 2])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_line((pC, pD))
        ...         self.draw_line((pB, pE))
        ...         self.draw_segment((pB, pA))
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B"), (pC, "C"), (pD, "D"), (pE, "E")]
        ...         )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineLlFrom")
        >>> result.is_file()
        True
        >>>
        ```

        Parameters
        ----------
        pt

        Returns
        -------

        """
        return Line(pt, pt + self.pB - self.pA)

    parallel_from = ll_from
    """alias of ll_from"""

    def ortho_from(self, pt:Point)->"Line":
        r"""

        ![LineOrthoFrom](../zzz-media/images/LineOrthoFrom.png)

        ```pycon
        >>> pA = Point(1, 1); pB = Point(3, 2)
        >>> lAB = Line(pA, pB)
        >>> pC = Point(1, 3)
        >>> lCD = lAB.ortho_from(pC)
        >>> pD = lCD.pb
        >>> assert lAB.is_orthogonal(lCD)
        >>> axis = Blueprint.make_axis([0, 3], [1, 5])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_line((pA, pB)); self.draw_line((pC, pD))
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")]
        ...         )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineOrthoFrom")
        >>> result.is_file()
        True
        >>>
        ```

        Parameters
        ----------
        pt

        Returns
        -------

        """
        v = (self.pB - self.pA) * Point(0, 1)
        return Line(pt - v, pt + v)

    orthogonal_from = ortho_from
    r"""Alias of ortho_from"""

    def mediator(self)-> "Line":
        r"""

        ![LineMediator](../zzz-media/images/LineMediator.png)

        ```pycon
        >>> pA = Point(0,0); pB = Point(5, 0)
        >>> lAB = Line(pA, pB)
        >>> pM = lAB.mid
        >>> mediator = lAB.mediator()
        >>> axis = Blueprint.make_axis([0, 5], [-3, 3])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_line((pA, pB)); self.draw_segment( mediator.get() )
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B"), (pM, "M")]
        ...         )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineMediator")
        >>> result.is_file()
        True
        >>>
        ```

        Returns
        -------

        """
        m = self.mid
        v = self.pB - m
        pa = m + Point(-v.imag,  v.real)
        pb = m + Point( v.imag, -v.real)
        return Line( pa, pb )

    def collinear_at_distance(self, d)-> "Line":
        r"""

        ![LineCollinearAtDistance](../zzz-media/images/LineCollinearAtDistance.png)

        ```pycon
        >>> pA = Point(0,0); pB = Point(5, 2)
        >>> lAB = Line(pA, pB)
        >>> ln = lAB.collinear_at_distance(-1)
        >>> pC, pD = ln.get()
        >>> axis = Blueprint.make_axis([0,5],[0,2])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_line((pA, pB)); self.draw_line((pC, pD))
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")]
        ...         )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineCollinearAtDistance")
        >>> result.is_file()
        True
        >>>
        ```

        Parameters
        ----------
        d

        Returns
        -------

        """
        u = self.l_orthogonal_at(self.pA, d)
        v = self.r_collinear_at(u)
        return Line(u, v)

    def intersect(self, other:"Line")-> Point|None:
        r"""

        ![LineIntersect](../zzz-media/images/LineIntersect.png)

        ```pycon
        >>> pI = Point(8,6); pA = Point(6,7); pB = Point(2, 9)
        >>> pC = Point(10, 9); pD = Point(4, 0)
        >>> lAB = Line(pA, pB); lCD = Line(pC, pD)
        >>> calIntersection = lAB.intersect(lCD)
        >>> assert pI.identity(calIntersection)
        >>> axis = Blueprint.make_axis([0, 10],[0, 10], length_scale=0.75)
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_line((pA, pB), k=0.65); self.draw_line((pC, pD),k=0.1)
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B")]
        ...         )
        ...         self.draw_labeled_points(
        ...             [(pC, "C"), (pD, "D")]
        ...         )
        ...         self.draw_labeled_points(
        ...             [(pI, "I")]
        ...         )
        ...         self.draw_point(calIntersection)
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineIntersect")
        >>> result.is_file()
        True
        >>>
        ```

        Parameters
        ----------
        other

        Returns
        -------

        """
        return intersection_ll(self, other)

    def equidistant_with(self, l:"Line")-> "list[Line]":
        r"""return the (two) locus of the points  equidistant from the line and from the line l

        ![LineEquidistantWith](../zzz-media/images/LineEquidistantWith.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(0,0); pB = Point(4, 1); pC = Point(0, 3); pD = Point(4, 2)
        >>> lAB = Line(pA, pB); lCD = Line(pC, pD)
        >>> b1,b2 = lAB.equidistant_with(lCD)
        >>> pI = lAB.intersect(lCD)
        >>> pE = b1.report(3, pI); pF = b1.report(-3, pI)
        >>> pG = b2.report(3, pI); pH = b2.report(-3, pI)
        >>> from manim_euclid import Blueprint, BlueprintImg, render_manim_image
        >>> import manim as mn
        >>> axis = Blueprint.make_axis([0, 6],[0,3])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_line((pA, pB), k=(0,1.1) ); self.draw_line((pC, pD), k=(0,1.1) )
        ...         self.draw_line((pE, pF), k=0.1, stroke_color=mn.RED)
        ...         self.draw_line((pG, pH), k=0, stroke_color=mn.RED_B)
        ...         self.draw_labeled_points(
        ...             [(pI, "I"), (pA, "A"), 
        ...             (pB, "B"), (pC, "C"), 
        ...             (pD, "D")]  # ty: ignore[invalid-argument-type]
        ...         )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineEquidistantWith")
        >>> result.is_file()
        True
        >>>
        ```

        Parameters
        ----------
        l:Line

        Returns
        -------
        """
        return lines_equidistant_(self, l)

    def swap_line(self)-> "Line":
        r"""[tkz-elements:12.8.8]
        This method is not intended for frequent use, but it can be useful in specific contexts.
        When a line is created, it is defined by two points—pa and pb—which determine the direction of the line.
        In certain geometric constructions (notably involving conics),
        the orientation of the line can affect the outcome of computations or methods.

        Returns
        -------

        """
        return Line(self.pB, self.pA)

    # -------------------------
    # Method return a circle -> return a pair of center and through points of a circle
    # -------------------------
    def circle(self, swap:bool=False)-> CircleShape:
        r"""
        returns a circle with center is pa, and though pb, or swapped if swap is true.

        ![LineCircle](../zzz-media/images/LineCircle.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(0,0); pB = Point(1,1)
        >>> lAB = Line(pA, pB)
        >>> cAB = lAB.circle(); cBA = lAB.circle(swap=True)
        >>> from manim_euclid import Blueprint, BlueprintImg, render_manim_image
        >>> axis = Blueprint.make_axis([0,1],[0,1])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_circle( (cAB.pC, cAB.pT) )
        ...         self.draw_circle( (cBA.pC, cBA.pT) )
        ...         self.draw_line((pA, pB))
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineCircle")
        >>> result.exists()
        True
        >>>
        ```

        Parameters
        ----------
        swap

        Returns
        -------

        """
        if swap:
            return CircleShape(self.pB, self.pA)
        return CircleShape(self.pA, self.pB)

    def diameter(self, swap=False)-> CircleShape:
        r"""
        returns a circle with this segment as diameter
        
        ![LineDiameter](../zzz-media/images/LineDiameter.png)

        ```pycon
        >>> pA = Point(0,0); pB = Point(1,1)
        >>> lAB = Line(pA, pB)
        >>> circle = lAB.diameter()
        >>> axis = Blueprint.make_axis([0,1],[0,1])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_circle( (circle.pC, circle.pT) )
        ...         self.draw_points( [pA, pB, lAB.mid] )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineDiameter")
        >>> result.is_file()
        True
        >>>
        ```

        Returns
        -------

        """
        center = self.mid
        if not swap:
            return CircleShape(center, self.pB)
        return CircleShape(center, self.pA)


    # Methods return triangle -> return a tuple of three vertices of triangle
    def equilateral(self, swap:bool=False)-> TriangleShape:
        r"""

        ![LineEquilateral](../zzz-media/images/LineEquilateral.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(0, 2); pB = Point(3, 1)
        >>> lAB = Line(pA, pB)
        >>> pC = lAB.equilateral().pC
        >>> pD = lAB.equilateral(swap=True).pC
        >>> axis = Blueprint.make_axis([0, 3],[-1, 4])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_polygon( [pA, pD, pB, pC] )
        ...         self.draw_segment((pA, pB))
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")]
        ...         )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineEquilateral")
        >>> result.is_file()
        True
        >>>
        ```

        Parameters
        ----------
        swap

        Returns
        -------

        """
        direction = -math.pi/3 if swap else math.pi/3
        pt = self.pA.rotate(direction, self.pB)
        return TriangleShape(self.pA, self.pB, pt)

    def isosceles(self, a:float, swap:bool=False)-> TriangleShape:
        r"""
        ![LineIsosceles](../zzz-media/images/LineIsosceles.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(1,2); pB = Point(3,1)
        >>> lAB = Line(pA, pB)
        >>> tABC = lAB.isosceles(4)
        >>> axis = Blueprint.make_axis([1,3],[1,4])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_polygon([pA, pB, tABC.pC])
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B"), (tABC.pC, "C")]
        ...         )
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineIsosceles")
        >>> result.is_file()
        TRUE
        >>>
        ```

        Parameters
        ----------
        a

        Returns
        -------

        """
        c1 = circle.radius(self.pA, a)
        c2 = circle.radius(self.pB, a)
        pta, ptb = intersection_cc(c1, c2)
        _angle_1 = get_angle_normalize(self.pA, self.pB, pta)
        _angle_2 = get_angle_normalize(self.pA, self.pB, ptb)
        if _angle_1 < _angle_2:
            pt1 = pta; pt2 = ptb
        else:
            pt1 = ptb; pt2 = pta
        if swap:
            return TriangleShape(self.pA, self.pB, pt2)
        else:
            return TriangleShape(self.pA, self.pB, pt1)


    def school(self, swap:bool=False)-> TriangleShape:
        r"""

        ![LineSchool](../zzz-media/images/LineSchool.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> from manim_euclid import Blueprint, BlueprintImg, render_manim_image
        >>> pA = Point(0,0); pB = Point(4,0)
        >>> lAB = Line(pA, pB)
        >>> tABC = lAB.school()
        >>> axis = Blueprint.make_axis([0,4],[0,3])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_polygon( [pA, pB, tABC.pC] )
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B"), (tABC.pC, "C")]
        ...         )
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineSchool")
        >>> result.is_file()
        TRUE
        >>>
        ```
        Parameters
        ----------
        swap

        Returns
        -------

        """
        an1, an2 = (math.pi/3, -math.pi/6) if swap else (math.pi/6, -math.pi/3)
        pta:Point = self.pA.rotate(an1, self.pB)
        ptb:Point = self.pB.rotate(an2, self.pA)

        pt = intersection_ll( (self.pA, pta), (self.pB, ptb) )        
        if pt is None:
            raise LineError(Line.school, "the line is degenerate (its two points are (almost) identical)")
        return TriangleShape(self.pA, self.pB, pt)



    def half(self, swap:bool=False)-> TriangleShape:
        r"""
        ![LineHalf](../zzz-media/images/LineHalf.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> from manim_euclid import Blueprint, BlueprintImg, render_manim_image
        >>> pA = Point(0,0); pB = Point(4,0)
        >>> lAB = Line(pA, pB)
        >>> tABC = lAB.half()
        >>> axis = Blueprint.make_axis([0,4],[0,3])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_polygon([pA, pB, tABC.pC])
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B"), (tABC.pC, "C")]
        ...         )
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineHalf")
        >>> result.is_file()
        TRUE
        >>>
        ```


        Parameters
        ----------
        swap

        Returns
        -------

        """
        x = self.mid
        o, ccw = (self.pA, True) if swap else (self.pB, False)
        pt = rotate90(o, x, ccw=ccw)
        return TriangleShape(self.pA, self.pB, Point(pt.real, pt.imag))



    def two_angles(self, angle_a:float, angle_b:float, swap:bool=False)-> TriangleShape:
        r"""
        ![LineTwoAngles](../zzz-media/images/LineTwoAngles.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> from manim_euclid import Blueprint, BlueprintImg, render_manim_image
        >>> pA = Point(0,0); pB = Point(4,0)
        >>> lAB = Line(pA, pB)
        >>> tABC = lAB.two_angles(math.pi/6, 2*math.pi/5)
        >>> axis = Blueprint.make_axis([0,4],[0,3])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_polygon([pA, pB, tABC.pC])
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B"), (tABC.pC, "C")]
        ...         )
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineTwoAngles")
        >>> result.is_file()
        TRUE
        >>>
        ```

        Parameters
        ----------
        angle_a
        angle_b

        Returns
        -------

        """
        (alpha, beta) = (-angle_a, angle_b) if swap else (angle_a, -angle_b)
        pta = self.pA.rotate(alpha, self.pB)
        ptb = self.pB.rotate(beta, self.pA)
        pt = intersection_ll( (self.pA, pta), (self.pB, ptb) )
        if pt is None:
            raise LineError(self.two_angles, "Cannot construct a triangle")
        return TriangleShape(self.pA, self.pB, pt)

    def s_x_s(self, d1:float, d2:float, swap:bool=False)-> TriangleShape:
        r"""
        ![LineSXS](../zzz-media/images/LineSXS.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> from manim_euclid import Blueprint, BlueprintImg, render_manim_image
        >>> pA = Point(0,0); pB = Point(5,0)
        >>> lAB = Line(pA, pB)
        >>> tABC = lAB.s_x_s(3, 4)
        >>> axis = Blueprint.make_axis([0,5],[0,4])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_polygon([pA, pB, tABC.pC])
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B"), (tABC.pC, "C")]
        ...         )
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineSXS")
        >>> result.is_file()
        TRUE
        >>>
        ```

        Parameters
        ----------
        d1
        d2

        Returns
        -------

        """
        pta = self.pA + Point(d1, 0)
        ptb = self.pB + Point(d2, 0)
        i, j = intersection_cc( (self.pA, pta), (self.pB, ptb) )
        an = get_angle_normalize(self.pA, self.pB, i)
        if an < 0: (i, j) = (j, i)
        if swap: return TriangleShape(self.pA, self.pB, j)
        return TriangleShape(self.pA, self.pB, i)

    def s_a_x(self, d:float, an:float, swap:bool=False)-> TriangleShape:
        r"""
        [tkz-elements:12.9.7]
        This method constructs a triangle from a given base (the line), a side length,
        and the angle between that side and the base.

        It corresponds to the classical SAS configuration (Side–Angle–Side).
        The side of length d is placed at the first point pa of the base,
        and the angle an (in degrees) is formed between this side and the base.

        If the optional argument ⟨”swap”⟩ is provided, the side and angle are instead applied from the second point pb,
        effectively mirroring the triangle across the base.

        ![LineSAX](../zzz-media/images/LineSAX.png)

        ```pycon
        >>> import math
        >>> from euclid_geometry import Point, Line
        >>> from manim_euclid import Blueprint, BlueprintImg, render_manim_image
        >>> pA = Point(0,0); pB = Point(5,0)
        >>> lAB = Line(pA, pB)
        >>> tABC = lAB.s_a_x(3, math.pi/3)
        >>> axis = Blueprint.make_axis([0,5],[0,3])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_polygon([pA, pB, tABC.pC])
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B"), (tABC.pC, "C")]
        ...         )
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineSAX")
        >>> result.exists()
        TRUE
        >>>
        ```
       
        Parameters
        ----------
        d:float
        an:float

        Returns
        -------

        """
        x = report(self, d)
        phi = -an if swap else an
        pt = self.pA.rotate(phi, x)        
        return TriangleShape(self.pA, self.pB, pt)

    def  x_a_s(self, d:float, an:float, swap:bool=False)-> TriangleShape:
        r"""        
        ![LineXAS](../zzz-media/images/LineXAS.png)

        ```pycon
        >>> import math
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(0,0); pB = Point(5,0)
        >>> lAB = Line(pA, pB)
        >>> tABC = lAB.x_a_s(3, math.pi/3)
        >>> from manim_euclid import Blueprint, BlueprintImg, render_manim_image
        >>> axis = Blueprint.make_axis([0,5],[0,3])
        >>> class Draw(BlueprintImg):
        ...     def construct(self):
        ...         self.setup_axis(axis)
        ...         self.draw_polygon([pA, pB, tABC.pC])
        ...         self.draw_labeled_points(
        ...             [(pA, "A"), (pB, "B"), (tABC.pC, "C")]
        ...         )
        ...
        >>> result = render_manim_image(lambda: Draw(), "LineXAS")
        >>> result.exists()
        TRUE
        >>>
        ```
        """
        x = report((self.pB, self.pA), d)
        phi = an if swap else -an
        pt = self.pB.rotate(phi, x)
        return TriangleShape(self.pA, self.pB, pt)

    def s_x_a(self, d:float, an:float, swap:bool=False) -> TriangleShape:
        return Line.__angle_side(self, d, an, swap=swap)

    @classmethod
    def __angle_side(cls, l:LineLike, d:float, an:float, swap:bool)  -> TriangleShape:
        r"""
        """
        (pA, pB) = l
        x:Point = pB.rotate(-an, pA)
        y:Point = report( (pA,pB) , d)
        intersections = intersection_lc( (pB, x), (pA, y) )
        if len(intersections) == 0:
            raise LineError(Line.__angle_side, "no solution for these data")
        if len(intersections)  == 1: # unique solution
            return TriangleShape(pA, pB, intersections[0])
        (u, v) = intersections
        if abs(pB - u) < abs(pB - v):
            (u, v) = (u, v)
        if swap :
            if (v - pB).modulus < EPSILON:
                raise LineError(Line.__angle_side, "the second solution is a degenerate triangle")
            return TriangleShape(pA, pB, v)
        return TriangleShape(pA, pB, u)
        

    def  a_x_s(self, d:float, an:float, swap:bool=False)-> TriangleShape:
        r"""
        counterpart of [`s_x_a`][~.s_x_a]        
        """ 
        return Line.__angle_side( (self.pB, self.pA), d, -an, swap=swap )
        

##########################################
# above this line are done

# below this line are not finished
##########################################

    # -----------------------
    # Method return a sacred triangle -> return a tuple of three vertices of triangle
    # -----------------------
    def gold(self)-> TriangleShape:
        r"""
        """
        return None

    def  golden(self)-> TriangleShape:
        r"""
        """
        return

    def  golden_gnomon(self)-> TriangleShape:
        r"""
        """
        return

    def pythagoras(self)-> TriangleShape:
        r"""
        """
        return None

    # -----------------------
    # Method return a square -> return a pair of adjacent vertex of a square
    # -----------------------
    def square(self, swap=False)-> SquareShape:
        r"""
        """
        return
##############################################
# above this line are not finish



    # -----------------------
    # Transformation
    # -----------------------


# below this line are done
##############################################    
    @overload
    def projection(self, obj:Point) -> Point: ...
    @overload
    def projection(self, obj:PointSequence|list[Point]) -> list[Point]: ...
    def projection(self, obj:Point|PointSequence|list[Point])-> Point|list[Point]:
        r"""[tkz-elements:12.13.1] This method projects one or more points orthogonally onto the line.
        The argument obj may be:

        * a single point object (e.g., z.P),
        * a list of point objects.

        The result is either:

        * a single projected point, if the input is a point,
        * a table of projected points, if the input is a list.

        This method is useful for constructing foots of perpendiculars or projecting configurations onto a supporting
        line.
        """
        if isinstance(obj, Point):
            return projection_p_on_l(self, obj)
        return [projection_p_on_l(self, e) for e in obj]


    @overload
    def projection_ll(self,l:LineLike, obj:Point) -> Point: ...
    @overload
    def projection_ll(self,l:LineLike, obj:PointSequence|list[Point]) -> list[Point]: ...
    def projection_ll(self,l:LineLike, obj:Point|PointSequence|list[Point])-> Point|list[Point]:
        r"""[tkz-elements:12.13.2] This method performs a projection of a point or a group of 
        points onto a line that is parallel to another reference line.

        Unlike the standard orthogonal projection (using the line itself), 
        this method projects onto a line that is parallel to the reference line `l`, 
        and not necessarily coincident with it.

        The method accepts the following arguments:

        * l — a line object that defines the direction of the projection,
        * obj — a point or a list of points to be projected.

        The projection is computed along lines parallel to `l`. The result is:

        * a projected point, if the input is a single point,
        * a list of projected points, if the input is a table.
        """
        if isinstance(obj, Point):
            return projection_parallel(self, l, obj)
        return [projection_parallel(self, l, e) for e in obj]
            
    @overload
    def affinity(self, l:"Line", k:float, obj:Point) -> Point: ...
    @overload
    def affinity(self, l:"Line", k:float, obj:PointSequence) -> PointSequence: ...
    @overload
    def affinity(self, l:"Line", k:float, obj:list[Point]) -> list[Point]:...
    def affinity(self, l:"Line", k:float, obj:Point|PointSequence|list[Point])-> Point|PointSequence|list[Point]:
        r"""[tkz-elements:12.13.3] The introduction of parallel projection onto a given direction 
        allows the definition of a new geometric transformation: affinity.

        This method applies an affine transformation to a point or a group of points, 
        using the line L to define the direction of the transformation. 
        The points are projected onto the line associated with the current object along lines parallel to L.

        Accepted arguments:
        * L — a line object defining the direction of the affinity,
        * obj, ... — points or objects. A line, a triangle, a quadrilateral and a parallelogram keep their class; 
        a square and a rectangle become parallelograms; 
        a circle and an ellipse become an ellipse (or a circle). Other objects raise an error.

        This transformation preserves parallelism and the ratio of distances along lines parallel to the axis of affinity.
        """
        def f (p:Point) -> Point: 
            return _affinity(self, l, k, p)
        if isinstance(obj, Point):return f(obj)
        if isinstance(obj, PointSequence):
            return obj.affine(f, "Line.affinity", False, abs(k) < EPSILON)        
        return [f(e) for e in obj]
        

    @overload
    def translation(self, obj:Point) -> Point: ...
    @overload
    def translation(self, obj:PointSequence) -> PointSequence: ...
    @overload
    def translation(self, obj:list[Point]) -> list[Point]: ...    
    def translation(self, obj:Point|PointSequence|list[Point])-> Point|PointSequence|list[Point]:
        r"""        
        """
        u = self.pB - self.pA
        def f(p:Point) -> Point:
            return _translation(u, p)
        if (isinstance(obj,Point)): return f(obj)
        points = [ f(p) for p in obj ] 
        if (isinstance(obj, PointSequence)):
            return type(obj)(*points)
        return points

# above this line are done
##########################################


##########################################
# below this line are not finished

# work in process
    @overload
    def reflection(self, obj:Point) -> Point: ...
    @overload
    def reflection(self, obj:PointSequence) -> PointSequence: ...
    @overload
    def reflection(self, obj:list[Point]) -> list[Point]: ...
    def reflection(self, obj: Point|PointSequence|list[Point]) -> Point|PointSequence|list[Point]:
        r"""[tkz-elements 12.13.5.]
        This method performs an axial (orthogonal) reflection with respect to the line. 
        It corresponds to a symmetry with respect to the axis defined by the segment 
        from pa to pb.

        Each argument can be a point or one of the following objects: 
        a line, a circle, a triangle, a square, a rectangle, a quadrilateral or a 
        parallelogram.         
        """
        if (isinstance(obj,Point)): return _symmetry_axial(self, obj)
        points = [ _symmetry_axial(self, p) for p in obj ]
        if (isinstance(obj,PointSequence)):
            return type(obj)(*points)
        return points

class LineError(ValueError):
    def __init__(self, method, message, *args):
        super().__init__(message, *args)
        self.method = method

    def __str__(self):
        name = getattr(self.method, "__qualname__", str(self.method))
        return f"{name}: {super().__str__()}"



# private functions
# --------------------
def div_harmonic_int_(a:Point, b:Point, n:Point)-> Point:
    k = abs(a - n) / abs(b - n)
    return Point( barycenter( (a, 1), (b, k) ) )


def div_harmonic_ext_(a:Point, b:Point, n:Point)-> Point:
    k = abs(a - n) / abs(b - n)
    return Point( barycenter((a, 1), (b, -k)) )


def orthogonal_at_(a:Point, b:Point, pt:Point, k:float=1):
    return pt + k * (b - a) * Point(0, 1)

def lines_equidistant_(l1:"Line", l2:"Line")-> "list[Line]":
    c, d = l2.get()
    if l1.is_parallel(l2):
        distance = l2.distance(c)
        sign = signum( l1.side_line(c) )
        mid = l1.collinear_at_distance(sign * distance / 2)
        return [mid]
    i = l1.intersect(l2)
    u = l1.report(1, i)
    up = l1.report(-1, i)
    v = l2.report( 1, i)
    # vp = l2.report(-1, i)
    b1 = Line(u, v).mediator()
    b2 = Line(v, up).mediator()
    return [b1, b2]


