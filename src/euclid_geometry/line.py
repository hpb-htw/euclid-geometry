import math
from enum import Enum
from random import random

from .aux import EPSILON, INV_PHI, TAU, signum
from .point import Point, PointPosition, PointSequence

from .shape import TriangleShape, CircleShape, SquareShape

from .vector import Vector
from .mathtools import angle_normalize, barycenter, is_linear_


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
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> pa = Point(1, 1); pb = Point(4, 3)
        >>> lAB = Line(pa, pb)
        >>> pM = lAB.mid                # Midpoint
        >>> pw = lAB.west               # west point
        >>> pe = lAB.east               # east point
        >>> pn = lAB.north_pa           # north of pa
        >>> ps = lAB.south_pb           # south of pb
        >>> slope = lAB.slope           # slope
        >>> length = lAB.length          # length of segment [ab]
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([-3, 8],[-3,7])
        ...     bp = BlueprintImage(axis,add_coordinates=False, add_grid=False)
        ...     bp.draw_line(pa, pb)
        ...     bp.draw_labeled_points(
        ...         (pa,"a"), (pb, "b"), (pM, r"\text{mid}"),
        ...         (pe, r"\text{east}"), (pw, r"\text{west}"), direction_deg=0
        ...     )
        ...     bp.draw_labeled_points(
        ...         (pn, r"\text{north\_pa}"), (ps, r"\text{south\_pb}")
        ...     )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineConstructor")
        >>> img.exists()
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
    def pa(self):
        return self._pa

    @property
    def pb(self):
        return self._pb

    def __getitem__(self, index: int) -> Point:
        if index == 0: return self.pa
        if index == 1: return self.pb
        raise IndexError("Index must be 0 or 1")

    def __len__(self) -> int:
        return 2

    def get(self) -> tuple[Point, Point]:
        return self.pa, self.pb

    def distance(self, pt) -> float:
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
        return distance_(self.pa, self.pb, pt)
    pass

    def side_line(self, pt:Point)-> int:
        r"""
        Checks side of a point in relation with line.

        ![LineSideLine](../zzz-media/images/LineSideLine.png)

        Usage:

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> pA = Point(2,1); pB = Point(4, 3)
        >>> lAB = Line(pA, pB)
        >>> pointOn = Point(3, 2); point_left = Point(2,4); point_right = Point(4,1.5)
        >>> lAB.side_line(pointOn)
        0
        >>> lAB.side_line(point_left)
        1
        >>> lAB.side_line(point_right)
        -1
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([0, 5], [0, 5])
        ...     bp = BlueprintImage(axis, add_coordinates=False)
        ...     bp.draw_line(pA, pB)
        ...     bp.draw_labeled_points(
        ...         (pA, "A"), (pB, "B"), (pointOn, r"0\; \text{on}"),
        ...         (point_left, r"1\; \text{left}"),
        ...         direction_deg= 0
        ...     )
        ...     bp.draw_labeled_points(
        ...         (point_right, r"-1\; \text{right}"), direction_deg= 0, radius=1
        ...     )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineSideLine")
        >>> img.exists()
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
        det = (self.pa - self.pb) ^ (self.pa - pt)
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
        >>> lAB.position(pO) == PointPosition.ON
        True
        >>> pG = Point(0, 1)
        >>> lAB.position(pG) == PointPosition.OUT
        True
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([-1, 2], [-1, 2])
        ...     bp = BlueprintImage(axis, add_coordinates=False)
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
        a = self.pa; b = self.pb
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
        >>> lAB.segment_position(pC) == PointPosition.ON
        True
        >>> pD = pA.shift_collinear_to(pB, -0.75)
        >>> lAB.segment_position(pD) == PointPosition.OUT
        True
        >>> pE = pA.shift_orthogonal_to(pB, 1)
        >>> lAB.segment_position(pE) == PointPosition.OUT
        True
        >>> from manim_euclid import BlueprintImage, render_manim_image, STYLE
        >>> import manim as mn
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([-1, 2], [-1, 2])
        ...     bp = BlueprintImage(axis, add_coordinates=False)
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
        a = self.pa; b = self.pb
        is_on_segment = (pt - a).modulus + (pt - b).modulus - (b - a).modulus < eps
        return PointPosition.ON if is_on_segment else PointPosition.OUT

    def where_on_line(self, pt:Point, epsilon:float=EPSILON)-> 'PointLineRelation|None':
        r"""
        ![LineWhereOnLine](../zzz-media/images/LineWhereOnLine.png)

        ```pycon
        >>> from euclid_geometry import Point, Line, PointLineRelation
        >>> pA = Point(5, 6); pB = Point(11,3)
        >>> lAB = Line(pA, pB)
        >>> pC = Point(9, 4); pD = Point(3, 7); pE = Point(13, 2); pF = Point(4,3)
        >>> lAB.where_on_line(pC) == PointLineRelation.BETWEEN
        True
        >>> lAB.where_on_line(pD) == PointLineRelation.BEFORE
        True
        >>> lAB.where_on_line(pE) == PointLineRelation.AFTER
        True
        >>> lAB.where_on_line(pF) is None
        True
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([2, 13], [1,8])
        ...     bp = BlueprintImage(axis, add_coordinates=False)
        ...     bp.draw_line(pA, pB)
        ...     bp.draw_labeled_points(
        ...         (pA, "A"), (pB, "B"), (pC, "C"), (pD, "D"), (pE, "E"), (pF, "F"),
        ...         direction_deg=90
        ...     )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineWhereOnLine")
        >>> img.exists()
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
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> pA = Point(0, 0); pB = Point(4, 2)
        >>> lAB = Line(pA, pB)
        >>> pC = Point(1, 2); pD = Point(5, 4)
        >>> lCD = Line(pC, pD)
        >>> lAB.is_parallel(lCD)
        True
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([0, 5], [0, 4])
        ...     bp = BlueprintImage(axis, add_coordinates=False)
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
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> import math
        >>> pA = Point(0, 0); pB = Point(0, 4)
        >>> lAB = Line(pA, pB)
        >>> pC = Point(5, 4)
        >>> lBC = Line(pB, pC)
        >>> lAB.is_orthogonal(lBC)
        True
        >>> pCenter = Point(2.5, 0); angle = -math.pi / 6
        >>> lABp = pCenter.rotate(angle, lAB)
        >>> lBCp = pCenter.rotate(angle, lBC)
        >>> lABp.is_orthogonal(lBCp)
        True
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([0, 5], [0, 4])
        ...     bp = BlueprintImage(axis, add_coordinates=False)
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
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> pA = Point(0, 0); pB = Point(3, 2)
        >>> lAB = Line(pA, pB)
        >>> pC = Point(0, 1); pD = Point(2, 2)
        >>> lCD = Line(pC, pD)
        >>> lAB.relation(lCD) == LineRelation.INTERSECT
        True
        >>> pE = Point(0,-1); pF = Point(3,1)
        >>> lEF = Line(pE, pF)
        >>> lAB.relation(lEF) == LineRelation.PARALLEL
        True
        >>> pG = Point(1, 2/3); pH = Point(2, 1 + 1/3)
        >>> lGH = Line(pG, pH)
        >>> lAB.relation(lGH) == LineRelation.IDENTICAL
        True
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([0, 3], [0, 2])
        ...     bp = BlueprintImage(axis, add_coordinates=False)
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
        l2
        epsilon

        Returns
        -------
        LineRelation.IDENTICAL
        LineRelation.PARALLEL
        LineRelation.INTERSECT
        """
        det = (self.pb - self.pa) ^ (l2.pb - l2.pa) # parallel of identical
        if abs(det) < EPSILON:
            line_on = (self.pb - self.pa) ^ (l2.pa - self.pa) # check if l2.pa is on self.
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
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([-1, 4],[0, 4])
        ...     bp = BlueprintImage(axis, add_coordinates=False)
        ...     bp.draw_line(pA, pB); bp.draw_line(pP, pN)
        ...     bp.draw_labeled_points(
        ...         (pA, "A"), (pB, "B"), (pM, "M"), (pN, "N"), (pP, "P"), (pO, "O"),
        ...         direction_deg=0
        ...     )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineReport")
        >>> img.exists()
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
        result = barycenter( (self.pa, 1 - t), (self.pb, t) )
        if pt :
            return Point(result + pt - self.pa)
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
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([0, 4], [-1, 2])
        ...     bp = BlueprintImage(axis, add_coordinates=False)
        ...     bp.draw_line(pA, pB)
        ...     bp.draw_labeled_points( (pA, "A"), (pB, "B"), (pG, "G"), direction_deg=0 )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineBarycenter")
        >>> img.exists()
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
        return Point( barycenter((self.pa, ka), (self.pb, kb)) )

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
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([-1,2], [-1, 2])
        ...     bp = BlueprintImage(axis, add_coordinates=False)
        ...     bp.draw_line(pA, pB, k=0.4)
        ...     bp.draw_labeled_points( (pA, "A"), (pB, "B"), (pI, "I"), (pJ, "J"), direction_deg=0 )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LinePoint")
        >>> img.exists()
        True
        >>>
        ```


        Parameters
        ----------
        r

        Returns
        -------

        """
        return Point( barycenter((self.pa, 1 - r),(self.pb, r)) )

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

        ![LineHarminicInt](../zzz-media/images/LineHarmonicInt.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(0,0); pB = Point(6,0)
        >>> lAB = Line(pA, pB)
        >>> pD = Point(8, 0)
        >>> pC = lAB.harmonic_int(pD)
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([0, 8], [0,1])
        ...     bp = BlueprintImage(axis, add_coordinates=False)
        ...     bp.draw_line(pA,pB, ka=0.2, kb=0.6)
        ...     bp.draw_labeled_points(
        ...         (pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")
        ...     )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineHarmonicInt")
        >>> img.exists()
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

        ![LineHarminicExt](../zzz-media/images/LineHarmonicExt.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(0,0); pB = Point(6,0)
        >>> lAB = Line(pA, pB)
        >>> pD = Point(5, 0)
        >>> pC = lAB.harmonic_ext(pD)
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([0, 8], [0,1])
        ...     bp = BlueprintImage(axis, add_coordinates=False)
        ...     bp.draw_line(pA,pB, ka=0.2, kb=0.6)
        ...     bp.draw_labeled_points(
        ...         (pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")
        ...     )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineHarmonicExt")
        >>> img.exists()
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
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([0, 8], [0,1])
        ...     bp = BlueprintImage(axis, add_coordinates=False)
        ...     bp.draw_line(pA,pB, ka=0.2, kb=0.6)
        ...     bp.draw_labeled_points(
        ...         (pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")
        ...     )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineHarmonicBoth")
        >>> img.exists()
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
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([0, 6], [0,1])
        ...     bp = BlueprintImage(axis, add_coordinates=False)
        ...     bp.draw_line(pA,pB)
        ...     bp.draw_labeled_points(
        ...         (pA, "A"), (pB, "B"), (pC, "C")
        ...     )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineGoldRatio")
        >>> img.exists()
        True
        >>>
        ```


        Returns
        -------

        """
        return self.pa + (self.pb - self.pa) * INV_PHI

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
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([0, 5], [0, 4])
        ...     bp = BlueprintImage(axis, add_coordinates=False)
        ...     bp.draw_line(pA, pB)
        ...     bp.draw_points(*roundsAboutA); bp.draw_points(*roundsAboutB)
        ...     bp.draw_labeled_points(
        ...         (pA, "A"), (pB, "B"), (pC, "C"), (pD, "D"),
        ...         direction_deg=-90
        ...     )
        ...     return  bp.get_scene()
        >>> img = render_manim_image(draw, "LineNormalize")
        >>> img.exists()
        True
        >>>
        ```
        """
        return self.pa + (self.pb - self.pa) / self.length

    def normalize_inv(self)-> Point:
        """S. `normalize_inv`"""
        return self.pb + (self.pa - self.pb) / self.length

    def r_collinear_at(self, pt:Point, ratio:float=1)-> Point:
        r"""

        ![LineRCollinar](../zzz-media/images/LineRCollinear.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(0,0); pB = Point(4, 0); pC = Point(1, 3)
        >>> lAB = Line(pA, pB)
        >>> pD = lAB.r_collinear_at(pC, 0.5)
        >>> pE = lAB.r_collinear_at(pC)
        >>> pF = lAB.l_collinear_at(pC, -3)
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([-2, 4], [0, 3])
        ...     bp = BlueprintImage(axis, add_coordinates=False)
        ...     bp.draw_line(pA, pB)
        ...     bp.draw_line(pE, pF)
        ...     bp.draw_labeled_points(
        ...         (pA, "A"), (pB, "B"), (pC, "C"), (pD, "D"), (pE, "E"), (pF, "F"),
        ...         direction_deg=-90
        ...     )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineRCollinear")
        >>> img.exists()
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
        return pt + ratio*(self.pb - self.pa)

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
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(0, 0); pB = Point(2, 0); pC = Point(1, 1)
        >>> lAB = Line(pA, pB)
        >>> pD = lAB.r_orthogonal_at(pC, 0.5)
        >>> pE = lAB.r_orthogonal_at(pC)
        >>> pF = lAB.l_orthogonal_at(pC, -3)
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([0, 2], [-3, 3])
        ...     bp = BlueprintImage(axis, add_coordinates=False)
        ...     bp.draw_line(pA, pB); bp.draw_line(pE, pF)
        ...     bp.draw_labeled_points(
        ...         (pA, "A"), (pB, "B"), direction_deg=-90
        ...     )
        ...     bp.draw_labeled_points(
        ...         (pC, "C"), (pD, "D"), (pE, "E"), (pF, "F"),
        ...         direction_deg=0
        ...     )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineROrthogonalAt")
        >>> img.exists()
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
        return orthogonal_at_(self.pa, self.pb, pt, ratio)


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
        return orthogonal_at_(self.pa, self.pb, pt, ratio)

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
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(1, 1); pB = Point(2, 2)
        >>> lAB = Line(pA, pB)
        >>> pC = lAB.north_pa; pD = lAB.south_pa
        >>> lCD = Line(pC, pD)
        >>> lBE = lCD.parallel_from(pB)
        >>> _, pE = lBE.get()
        >>> lCD.is_parallel(lBE)
        True
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([0, 4], [-1, 2])
        ...     bp = BlueprintImage(axis, add_coordinates=False)
        ...     bp.draw_line(pC, pD)
        ...     bp.draw_line(pB, pE)
        ...     bp.draw_segment(pB, pA)
        ...     bp.draw_labeled_points(
        ...         (pA, "A"), (pB, "B"), (pC, "C"), (pD, "D"), (pE, "E"),
        ...         direction_deg=-90
        ...     )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineLlFrom")
        >>> img.exists()
        True
        >>>
        ```

        Parameters
        ----------
        pt

        Returns
        -------

        """
        return Line(pt, pt + self.pb - self.pa)

    parallel_from = ll_from
    """alias of ll_from"""

    def ortho_from(self, pt:Point)->"Line":
        r"""

        ![LineOrthoFrom](../zzz-media/images/LineOrthoFrom.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(1, 1); pB = Point(3, 2)
        >>> lAB = Line(pA, pB)
        >>> pC = Point(1, 3)
        >>> lCD = lAB.ortho_from(pC)
        >>> pD = lCD.pb
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([0, 3],[1, 5])
        ...     bp = BlueprintImage(axis, add_coordinates=False)
        ...     bp.draw_line(pA, pB); bp.draw_line(pC, pD)
        ...     bp.draw_labeled_points(
        ...         (pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")
        ...     )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineOrthoFrom")
        >>> img.exists()
        True
        >>>
        ```

        Parameters
        ----------
        pt

        Returns
        -------

        """
        v = (self.pb - self.pa) * Point(0, 1)
        return Line(pt - v, pt + v)

    orthogonal_from = ortho_from
    r"""Alias of ortho_from"""

    def mediator(self)-> "Line":
        r"""

        ![LineMediator](../zzz-media/images/LineMediator.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(0,0); pB = Point(5, 0)
        >>> lAB = Line(pA, pB)
        >>> pM = lAB.mid
        >>> mediator = lAB.mediator()
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([0,5],[-3,3])
        ...     bp = BlueprintImage(axis, add_coordinates=False)
        ...     bp.draw_line(pA, pB); bp.draw_segment(*mediator.get())
        ...     bp.draw_labeled_points(
        ...         (pA, "A"), (pB, "B"), (pM, "M")
        ...     )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineMediator")
        >>> img.exists()
        True
        >>>
        ```

        Returns
        -------

        """
        m = self.mid
        v = self.pb - m
        pa = m + Point(-v.im,  v.re)
        pb = m + Point( v.im, -v.re)
        return Line( pa, pb )

    def collinear_at_distance(self, d)-> "Line":
        r"""

        ![LineCollinearAtDistance](../zzz-media/images/LineCollinearAtDistance.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(0,0); pB = Point(5, 2)
        >>> lAB = Line(pA, pB)
        >>> ln = lAB.collinear_at_distance(-1)
        >>> pC, pD = ln.get()
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([0,5],[0,2])
        ...     bp = BlueprintImage(axis, add_coordinates=False)
        ...     bp.draw_line(pA, pB); bp.draw_line(pC, pD)
        ...     bp.draw_labeled_points(
        ...         (pA, "A"), (pB, "B"), (pC, "C"), (pD, "D"), direction_deg=-90
        ...     )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineCollinearAtDistance")
        >>> img.exists()
        True
        >>>
        ```

        Parameters
        ----------
        d

        Returns
        -------

        """
        u = self.l_orthogonal_at(self.pa, d)
        v = self.r_collinear_at(u)
        return Line(u, v)

################################################## Part 1


    def intersect(self, other:"Line")-> Point|None:
        r"""

        ![LineIntersect](../zzz-media/images/LineIntersect.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> pI = Point(8,6); pA = Point(6,7); pB = Point(2, 9)
        >>> pC = Point(10, 9); pD = Point(4, 0)
        >>> lAB = Line(pA, pB); lCD = Line(pC, pD)
        >>> calIntersection = lAB.intersect(lCD)
        >>> pI.identity(calIntersection)
        True
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([0, 10],[0, 10], length_scale=0.75)
        ...     bp = BlueprintImage(axis, add_coordinates=False)
        ...     bp.draw_line(pA, pB, ka=0.65); bp.draw_line(pC, pD,k=0.1)
        ...     bp.draw_labeled_points(
        ...         (pA, "A"), (pB, "B"), direction_deg=45
        ...     )
        ...     bp.draw_labeled_points(
        ...         (pC, "C"), (pD, "D"), direction_deg=0
        ...     )
        ...     bp.draw_labeled_points(
        ...         (pI, "I"), direction_deg=-90
        ...     )
        ...     bp.draw_point(calIntersection)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineIntersect")
        >>> img.exists()
        True
        >>>
        ```

        Parameters
        ----------
        other

        Returns
        -------

        """
        la = self.length
        lb = other.length
        if la < EPSILON or lb < EPSILON:
            return None

        a, b = self.get()
        c, d = other.get()
        x1, y1 = a.re, a.im
        x2, y2 = b.re, b.im
        x3, y3 = c.re, c.im
        x4, y4 = d.re, d.im
        det = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        if abs(det) < EPSILON*la*lb: # almost parallel
            return None

        nx = (x1 * y2 - y1 * x2) * (x3 - x4) - (x1 - x2) * (x3 * y4 - y3 * x4)
        ny = (x1 * y2 - y1 * x2) * (y3 - y4) - (y1 - y2) * (x3 * y4 - y3 * x4)
        return Point(nx/det, ny/det)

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
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> import manim as mn
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([0, 6],[0,3])
        ...     bp = BlueprintImage(axis, add_coordinates=False)
        ...     bp.draw_line(pA, pB, kb=1.1); bp.draw_line(pC, pD, kb=1.1)
        ...     bp.draw_line(pE, pF, k=0.1, stroke_color=mn.RED)
        ...     bp.draw_line(pG, pH, k=0, stroke_color=mn.RED_B)
        ...     bp.draw_labeled_points(
        ...         (pI, "I"), (pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")
        ...     )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineEquidistantWith.png")
        >>> img.exists()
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
        return Line(self.pb, self.pa)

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
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([0,1],[0,1])
        ...     bp = BlueprintImage(axis, add_coordinates=False)
        ...     bp.draw_circle( cAB.pCenter, cAB.pThrough )
        ...     bp.draw_circle( cBA.pCenter, cBA.pThrough )
        ...     bp.draw_line(pA, pB)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineCircle")
        >>> img.exists()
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
            return CircleShape(self.pb, self.pa)
        return CircleShape(self.pa, self.pb)

    def diameter(self, swap=False)-> CircleShape:
        r"""
        returns a circle with this segment as diameter
        
        ![LineDiameter](../zzz-media/images/LineDiameter.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(0,0); pB = Point(1,1)
        >>> lAB = Line(pA, pB)
        >>> circle = lAB.diameter()
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([0,1],[0,1])
        ...     bp = BlueprintImage(axis)
        ...     bp.draw_circle( circle.pCenter, circle.pThrough )
        ...     bp.draw_points( pA, pB, lAB.mid )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineDiameter")
        >>> img.exists()
        True
        >>>
        ```

        Returns
        -------

        """
        center = self.mid
        if not swap:
            return CircleShape(center, self.pb)
        return CircleShape(center, self.pa)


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
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([0, 3],[-1, 4])
        ...     bp = BlueprintImage(axis, add_coordinates=False)
        ...     bp.draw_polygon(pA, pD, pB, pC)
        ...     bp.draw_segment(pA, pB)
        ...     bp.draw_labeled_points(
        ...         (pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")
        ...     )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineEquilateral")
        >>> img.exists()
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
        pt = self.pa.rotate(direction, self.pb)
        return TriangleShape(self.pa, self.pb, pt)

    def isosceles(self, d:float, swap:bool=False)-> TriangleShape:
        r"""
        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(1,2); pB = Point(3,1)
        >>> lAB = Line(pA, pB)
        >>> tABC = lAB.isosceles(4)
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([1,3],[1,4])
        ...     bp = BlueprintImage(axis)
        ...     bp.draw_polygon(pA, pB, tABC.pC)
        ...     bp.draw_labeled_points(
        ...         (pA, "A"), (pB, "B"), (tABC.pC, "C")
        ...     )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineIsosceles")
        >>> img.exists()
        TRUE
        >>>
        ```
        Parameters
        ----------
        d

        Returns
        -------

        """
        return

    def school(self, swap:bool=False)-> TriangleShape:
        """
        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(0,0); pB = Point(4,0)
        >>> lAB = Line(pA, pB)
        >>> tABC = lAB.school()
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([0,4],[0,3])
        ...     bp = BlueprintImage(axis)
        ...     bp.draw_polygon(pA, pB, tABC.pC)
        ...     bp.draw_labeled_points(
        ...         (pA, "A"), (pB, "B"), (tABC.pC, "C")
        ...     )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineSchool")
        >>> img.exists()
        TRUE
        >>>
        ```
        Parameters
        ----------
        swap

        Returns
        -------

        """
        return

    def half(self, swap:bool=False)-> TriangleShape:
        """
        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(0,0); pB = Point(4,0)
        >>> lAB = Line(pA, pB)
        >>> tABC = lAB.half()
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([],[])
        ...     bp = BlueprintImage(axis)
        ...     bp.draw_polygon(pA, pB, tABC.pC)
        ...     bp.draw_labeled_points(
        ...         (pA, "A"), (pB, "B"), (tABC.pC, "C")
        ...     )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineHalf")
        >>> img.exists()
        TRUE
        >>>
        ```
        Parameters
        ----------
        swap

        Returns
        -------

        """
        return

    def  two_angles(self, angle_a:float, angle_b:float)-> TriangleShape:
        """
        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(0,0); pB = Point(4,0)
        >>> lAB = Line(pA, pB)
        >>> tABC = lAB.two_angles(math.pi/6, 2*math.pi/5)
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([0,4],[0,3])
        ...     bp = BlueprintImage(axis)
        ...     bp.draw_polygon(pA, pB, tABC.pC)
        ...     bp.draw_labeled_points(
        ...         (pA, "A"), (pB, "B"), (tABC.pC, "C")
        ...     )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineTwoAngles")
        >>> img.exists()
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
        return

    def  s_x_s(self, d1:float, d2:float)-> TriangleShape:
        """
        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(0,0); pB = Point(5,0)
        >>> lAB = Line(pA, pB)
        >>> tABC = lAB.s_x_s(3, 4)
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([],[])
        ...     bp = BlueprintImage(axis)
        ...     bp.draw_polygon(pA, pB, tABC.pC)
        ...     bp.draw_labeled_points(
        ...         (pA, "A"), (pB, "B"), (tABC.pC, "C")
        ...     )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineSXS")
        >>> img.exists()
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
        return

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

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(0,0); pB = Point(5,0)
        >>> lAB = Line(pA, pB)
        >>> tABC = lAB.s_a_x(3, math.pi/3)
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([0.5],[0,3])
        ...     bp = BlueprintImage(axis)
        ...     bp.draw_polygon(pA, pB, tABC.pC)
        ...     bp.draw_labeled_points(
        ...         (pA, "A"), (pB, "B"), (tABC.pC, "C")
        ...     )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineSAX")
        >>> img.exists()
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
        return

########################## part 2


    def  x_a_s(self, d:float, an:float, swap:bool=False)-> TriangleShape:
        """
        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pA = Point(0,0); pB = Point(5,0)
        >>> lAB = Line(pA, pB)
        >>> tABC = lAB.x_a_s(3, math.pi/3)
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([0,5],[0,3])
        ...     bp = BlueprintImage(axis)
        ...     bp.draw_polygon(pA, pB, tABC.pC)
        ...     bp.draw_labeled_points(
        ...         (pA, "A"), (pB, "B"), (tABC.pC, "C")
        ...     )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "LineXAS")
        >>> img.exists()
        TRUE
        >>>
        ```
        Parameters
        ----------
        d: float
        an: float
        swap: bool

        Returns
        -------

        """
        return

    def  s_X_a(self, d:float, an:float, swap:bool=False)-> TriangleShape:
        """
        ```pycon
        >>> from euclid_geometry import Point, Line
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
        Parameters
        ----------
        swap

        Returns
        -------

        """
        return

    def  a_X_s(self, d:float, an:float, swap:bool=False)-> TriangleShape:
        """
        ```pycon
        >>> from euclid_geometry import Point, Line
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
        Parameters
        ----------
        d
        an
        swap

        Returns
        -------

        """
        return


    # -----------------------
    # Method return a sacred triangle -> return a tuple of three vertices of triangle
    # -----------------------
    def  gold(self)-> TriangleShape:
        """

        ```pycon
        >>> from euclid_geometry import Point, Line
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
        return None

    def  golden(self)-> TriangleShape:
        """
        ```pycon
        >>> from euclid_geometry import Point, Line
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
        return

    def  golden_gnomon(self)-> TriangleShape:
        """
        ```pycon
        >>> from euclid_geometry import Point, Line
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

        Returns
        -------

        """
        return

    def pythagoras(self)-> TriangleShape:
        """
        ```pycon
        >>> from euclid_geometry import Point, Line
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

        Returns
        -------
        triangle_shape
        """
        return None

    # -----------------------
    # Method return a square -> return a pair of adjacent vertex of a square
    # -----------------------
    def square(self, swap=False)-> SquareShape:
        """
        ```pycon
        >>> from euclid_geometry import Point, Line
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
        Parameters
        ----------
        swap

        Returns
        -------

        """
        return

    # -----------------------
    # Transformation
    # -----------------------
    def projection(self, obj:Point|PointSequence)-> Point|PointSequence:
        """
        ```pycon
        >>> from euclid_geometry import Point, Line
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
        Parameters
        ----------
        obj

        Returns
        -------

        """
        return

    def projection_ll(self, obj:Point|PointSequence)-> Point|PointSequence:
        """
        ```pycon
        >>> from euclid_geometry import Point, Line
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
        Parameters
        ----------
        obj

        Returns
        -------

        """
        return

    def affinity(self, l:"Line", k:float, obj:Point|PointSequence)-> PointSequence:
        """
        ```pycon
        >>> from euclid_geometry import Point, Line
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
        Parameters
        ----------
        l
        k
        obj

        Returns
        -------

        """
        return

    def translation(self, obj:Point|PointSequence)-> PointSequence:
        """

        ```pycon
        >>> from euclid_geometry import Point, Line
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
        Parameters
        ----------
        obj

        Returns
        -------

        """
        return

    def  reflection(self, obj: Point|PointSequence) -> PointSequence:
        """

        ```pycon
        >>> from euclid_geometry import Point, Line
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
        Parameters
        ----------
        obj

        Returns
        -------

        """
        return

class LineError(ValueError):
    def __init__(self, method, message, *args):
        super().__init__(message, *args)
        self.method = method

    def __str__(self):
        name = getattr(self.method, "__qualname__", str(self.method))
        return f"{name}: {super().__str__()}"


class LineRelation(Enum):
    IDENTICAL = "IDENTICAL"
    PARALLEL = "PARALLEL"
    INTERSECT = "INTERSECT"


class PointLineRelation(Enum):
    """

    """
    BEFORE = "BEFORE"
    AFTER = "AFTER"
    BETWEEN = "BETWEEN"

# --------------------
def distance_(a, b, pt) -> float:
    return (projection_(a, b, pt) - pt).modulus


def projection_(pa: Point, pb: Point, pt: Point):
    if is_linear_(pa, pb, pt):
        return pt
    else:
        v = pb - pa
        z = ((pt - pa) @ v) / (v @ v)  # .. dot product
        return pa + z * v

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


