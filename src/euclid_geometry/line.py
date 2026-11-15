import math
from enum import Enum

from .aux import EPSILON, INV_PHI, TAU
from .point import Point, PointPosition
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
        >>> from manim_euclid import Blueprint, render_manim_image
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
        ...     grid = Blueprint.make_axis([-3, 8],[-3,7])
        ...     bp = Blueprint(grid,add_coordinates=False, add_grid=False)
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
        >>> from manim_euclid import Blueprint, render_manim_image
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
        ...     grid = Blueprint.make_axis([0, 5], [0, 5])
        ...     bp = Blueprint(grid, add_coordinates=False)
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
        >>> from manim_euclid import Blueprint, render_manim_image
        >>> def draw():
        ...     grid = Blueprint.make_axis([2, 13], [1,8])
        ...     bp = Blueprint(grid, add_coordinates=False)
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
        >>> from manim_euclid import Blueprint, render_manim_image
        >>> pA = Point(0, 0); pB = Point(4, 2)
        >>> lAB = Line(pA, pB)
        >>> pC = Point(1, 2); pD = Point(5, 4)
        >>> lCD = Line(pC, pD)
        >>> lAB.is_parallel(lCD)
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
        >>> from manim_euclid import Blueprint, render_manim_image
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
        >>> from manim_euclid import Blueprint, render_manim_image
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

    def report(self, r:float, pt:Point=None)-> Point:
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
        >>> from manim_euclid import Blueprint, render_manim_image
        >>> def draw():
        ...     grid = Blueprint.make_axis([-1, 4],[0, 4])
        ...     bp = Blueprint(grid, add_coordinates=False)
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
        >>> from manim_euclid import Blueprint, render_manim_image
        >>> def draw():
        ...     grid = Blueprint.make_axis([0, 4], [-1, 2])
        ...     bp = Blueprint(grid, add_coordinates=False)
        ...     bp.draw_line(pA, pB)
        ...     bp.draw_labeled_points( (pA, "A"), (pB, "B"), (pG, "G"), direction_deg=0 )
        ...     return bp.get_scene()
        ...     pass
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
        >>> from manim_euclid import Blueprint, render_manim_image
        >>> def draw():
        ...     grid = Blueprint.make_axis([-1,2], [-1, 2])
        ...     bp = Blueprint(grid, add_coordinates=False)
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
        >>> from manim_euclid import Blueprint, render_manim_image
        >>> def draw():
        ...     grid = Blueprint.make_axis([0, 8], [0,1])
        ...     bp = Blueprint(grid, add_coordinates=False)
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
        >>> from manim_euclid import Blueprint, render_manim_image
        >>> def draw():
        ...     grid = Blueprint.make_axis([0, 8], [0,1])
        ...     bp = Blueprint(grid, add_coordinates=False)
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
        >>> from manim_euclid import Blueprint, render_manim_image
        >>> def draw():
        ...     grid = Blueprint.make_axis([0, 8], [0,1])
        ...     bp = Blueprint(grid, add_coordinates=False)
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
        >>> from manim_euclid import Blueprint, render_manim_image
        >>> def draw():
        ...     grid = Blueprint.make_axis([0, 6], [0,1])
        ...     bp = Blueprint(grid, add_coordinates=False)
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
        >>> from manim_euclid import Blueprint, render_manim_image
        >>> def draw():
        ...     grid = Blueprint.make_axis([0, 5], [0, 4])
        ...     bp = Blueprint(grid, add_coordinates=False)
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

    def collinear_ratio(self, pt:Point, ratio:float=1)-> Point:
        return pt + ratio*(self.pb - self.pa)

    def collinear_length(self, pt:Point, length:float)-> Point:
        ratio = length/self.length
        return self.collinear_ratio(pt, ratio)

    def orthogonal_ratio(self, pt:Point, ratio:float=1)-> Point:
        pass

    def orthogonal_length(self, pt:Point, length:float)-> Point:
        pass

    def random(self)-> Point:
        pass

    def ll_from(self, pt:Point)-> "Line":
        r"""

        Parameters
        ----------
        pt

        Returns
        -------

        """
        pass

    parallel_from = ll_from
    """alias of ll_from"""

    def ortho_from(self, pt:Point)->"Line":
        pass

    def mediator(self)-> "Line":
        pass

    def equidistant_with(self, l:"Line")-> "Line":
        """return the (two) locus of the points  equidistant from the line and from the line l"""
        pass

    def collinear_at_distance(self, d)-> "Line":
        pass

    def swap_line(self)-> "Line":
        pass

    # Methods return triangle -> return a tuple of three vertices of triangle

    # Method return a sacred triangle -> return a tuple of three vertices of triangle

    # Method return a circle -> return a pair of center and through points of a circle

    # Method return a square -> return a pair of adjacent vertex of a square

    # Transformation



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
