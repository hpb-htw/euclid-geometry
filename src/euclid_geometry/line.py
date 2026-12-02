import math
from enum import Enum
from random import random
from typing import Protocol, Sequence, overload
from collections.abc import Iterable

from .aux import EPSILON, INV_PHI, TAU, signum
from .mathtools import (
    angle_normalize, 
    get_angle_normalize, 
    barycenter, 
    is_linear_
)
from .vector import Vector
from .point import Point, PointPosition, PointSequence, _translation
from .point_fn import rotate90

from .shape import (
    LineShape, LineLike, LineRelation, PointLineRelation,
    CircleShape, 
    TriangleShape, 
    SquareShape
)
from .line_fn import (
    _distance_l_p, _report, _projection_p_on_l, _projection_parallel, 
    _affinity, _symmetry_axial,
    _intersection_ll
)

from .circle_fn import(
    _radius,
    _intersection_lc,
    _intersection_cc
)



class Line:
    def __init__(self, pa: Point, pb: Point):
        r"""([tkz-elements:12.1])
        Create new line object with 2 points pa and pb.
        
        For example:
        To define a line passing through two points `A(1, 1)` and `B(5, 4)`, use the following:

        ```python
        from euclid_geometry import Point, Line
        pa = Point(1, 1); pb = Point(5, 4)
        lAB = Line(pa, pb)
        ```

        This creates a line object `lAB` representing

        * the infinite line passing through points `pa` and `pb`,
        * the segment [ab], which is used to compute properties such as the midpoint or direction.

        Properties of a line:

        ![LineConstructor](../zzz-media/images/LineConstructor.png)

        ```python
        --8<-- "line_test.py:LineConstructor"
        ```

        Parameters
        ----------
        pa
        pb
        """
        pi_halb = math.pi / 2
        self._mid = (pa + pb) / 2
        self._north_pa = pa.rotation( pi_halb, pb)
        self._south_pa = pa.rotation(-pi_halb, pb)
        self._north_pb = pb.rotation(-pi_halb, pa)
        self._south_pb = pb.rotation( pi_halb, pa)
        self._west = pa.rotation( pi_halb, self._north_pa)
        self._east = pb.rotation( pi_halb, self._south_pb)
        self._vec = Vector(pa, pb)
        self._slope = angle_normalize(self._vec.z.argument)
        self._length = self._vec.norm
        self._pa = pa
        self._pb = pb

    @property
    def type(self):
        return "line"

    @property
    def pa(self) -> Point:
        return self._pa

    @property
    def pb(self) -> Point:
        return self._pb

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

    

    # -----------------------
    # <PointSequence interface>
    def __getitem__(self, index: int) -> Point:
        if index == 0: return self.pa
        if index == 1: return self.pb
        raise IndexError("Index must be 0 or 1")

    def __len__(self) -> int:
        return 2
    
    def affine(self, f, name:str, similar:bool, degenerate:bool) -> "Line":
        return Line( f(self.pa), f(self.pb) )
    # </PointSequence interface>

    
    def get(self) -> tuple[Point, Point]:
        r"""
        returns tuple of two endpoints
        """
        return self.pa, self.pb

    def distance(self, pt:Point) -> float:
        r"""
        This method gives the distance from a point to a straight line.

        ![LineDistance](../zzz-media/images/LineDistance.png)

        ```python
        --8<-- "line_test.py:LineDistance"
        ```

        Parameters
        ----------
        pt

        Returns
        -------

        """
        return _distance_l_p((self.pa, self.pb), pt)
    pass

    def side_line(self, pt:Point)-> int:
        r"""
        Checks side of a point in relation with line.

        ![LineSideLine](../zzz-media/images/LineSideLine.png)


        ```python
        --8<-- "line_test.py:LineSideLine"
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

        ```python
        --8<-- "line_test.py:RelationPointLinePosition"
        ```

        """
        a = self.pa; b = self.pb
        det = (b - a) ^ (pt - a)
        return PointPosition.ON if abs(det) < eps else PointPosition.OUT

    def position_segment(self, pt: Point, eps: float = EPSILON)-> PointPosition:
        r"""check if a point is on the segment [a,b]

        ![RelationPointSegmentPosition](../zzz-media/images/RelationPointPositionSegment.png)

        ```python
        --8<-- "line_test.py:RelationPointPositionSegment"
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

    def where_on_line(self, pt:Point, epsilon:float=EPSILON)-> PointLineRelation|None:
        r"""
        ![LineWhereOnLine](../zzz-media/images/LineWhereOnLine.png)

        ```python
        --8<-- "line_test.py:LineWhereOnLine"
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

        * t < 0 : before pa ; 
        * 0..1 : between ; 
        * t > 1 : after pb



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

        ```python
        --8<-- "line_test.py:LineIsParallel"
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

        ```python
        --8<-- "line_test.py:LineIsOrthogonal"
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

    def is_equidistant(self, pt:Point) -> bool:
        r"""checks if the two endpoints of this line is equidistant to a point

        ![LineIsOrthogonal](../zzz-media/images/LineIsEquidistant.png)

        ```python
        --8<-- "line_test.py:LineIsEquidistant"
        ```

        Parameters
        ----------
        pt : Point
            Point to be checked

        Returns
        -------
        bool
            True if both endpoint have same distance to pt
        """
        return _is_equidistant(self, pt)

    def relation(self, l2: "Line", epsilon: float = EPSILON):
        r"""

        ![RelationLineLinePosition](../zzz-media/images/RelationLineLinePosition.png)
  
        ```python
        --8<-- "line_test.py:RelationLineLinePosition"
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

        
        ```python
        --8<-- "line_test.py:LineReport"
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
    point_at_distance = report

    def barycenter(self, ka:float, kb:float)-> Point:
        r"""
        [tkz-elements:12.7.3]
        This method returns the barycenter of the two points that define the line, weighted by the coefficients ka and kb.
        Geometrically, the barycenter lies on the line segment [𝐴𝐵] (or its extension) and divides it internally or
        externally, depending on the sign and ratio of the coefficients.

        ![LineBarycenter](../zzz-media/images/LineBarycenter.png)

        ```python
        --8<-- "line_test.py:LineBarycenter"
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

        ```python
        --8<-- "line_test.py:LinePoint"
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

        ![LineHarmonicInt](../zzz-media/images/LineHarmonicInt.png)

        ```python
        --8<-- "line_test.py:LineHarmonicInt"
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

        ```python
        --8<-- "line_test.py:LineHarmonicExt"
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

        ```python
        --8<-- "line_test.py:LineHarmonicBoth"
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

        ```python
        --8<-- "line_test.py:LineGoldRatio"
        ```


        Returns
        -------

        """
        return self.pa + (self.pb - self.pa) * INV_PHI

    def normalize(self)-> Point:
        r"""
        Normalize line (point at one unit distance) from pa

        ![LineNormalize](../zzz-media/images/LineNormalize.png)

        ```python
        --8<-- "line_test.py:LineNormalize"
        ```
        
        """
        return self.pa + (self.pb - self.pa) / self.length

    def normalize_inv(self)-> Point:
        """S. `normalize`"""
        return self.pb + (self.pa - self.pb) / self.length

    def r_collinear_at(self, pt:Point, ratio:float=1)-> Point:
        r"""

        ![LineRCollinear](../zzz-media/images/LineRCollinear.png)

        ```python
        --8<-- "line_test.py:LineRCollinear"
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

        ```python
        --8<-- "line_test.py:LineROrthogonalAt"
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

        ```python
        --8<-- "line_test.py:LineLlFrom"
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

        ```python
        --8<-- "line_test.py:LineOrthoFrom"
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

        ```python
        --8<-- "line_test.py:LineMediator"
        ```

        Returns
        -------

        """
        m = self.mid
        v = self.pb - m
        pa = m + Point(-v.imag,  v.real)
        pb = m + Point( v.imag, -v.real)
        return Line( pa, pb )

    def collinear_at_distance(self, d)-> "Line":
        r"""

        ![LineCollinearAtDistance](../zzz-media/images/LineCollinearAtDistance.png)

        ```python
        --8<-- "line_test.py:LineCollinearAtDistance"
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

    def intersect(self, other:"Line")-> Point|None:
        r"""

        ![LineIntersect](../zzz-media/images/LineIntersect.png)

        ```python
        --8<-- "line_test.py:LineIntersect"
        ```

        Parameters
        ----------
        other

        Returns
        -------

        """
        return _intersection_ll(self, other)

    def equidistant_with(self, l:"Line")-> "list[Line]":
        r"""return the (two) locus of the points  equidistant from the line and from the line l

        ![LineEquidistantWith](../zzz-media/images/LineEquidistantWith.png)

        ```python
        --8<-- "line_test.py:LineEquidistantWith"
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

        ```python
        --8<-- "line_test.py:LineCircle"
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

        ```python
        --8<-- "line_test.py:LineDiameter"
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

        ```python
        --8<-- "line_test.py:LineEquilateral"
        ``` 

        Parameters
        ----------
        swap

        Returns
        -------

        """
        direction = -math.pi/3 if swap else math.pi/3
        pt = self.pa.rotation(direction, self.pb)
        return TriangleShape(self.pa, self.pb, pt)

    def isosceles(self, a:float, swap:bool=False)-> TriangleShape:
        r"""
        ![LineIsosceles](../zzz-media/images/LineIsosceles.png)

        ```python
        --8<-- "line_test.py:LineIsosceles"
        ``` 

        Parameters
        ----------
        a

        Returns
        -------

        """
        c1 = _radius(self.pa, a)
        c2 = _radius(self.pb, a)
        pta, ptb = _intersection_cc(c1, c2)
        _angle_1 = get_angle_normalize(self.pa, self.pb, pta)
        _angle_2 = get_angle_normalize(self.pa, self.pb, ptb)
        if _angle_1 < _angle_2:
            pt1 = pta; pt2 = ptb
        else:
            pt1 = ptb; pt2 = pta
        if swap:
            return TriangleShape(self.pa, self.pb, pt2)
        else:
            return TriangleShape(self.pa, self.pb, pt1)


    def school(self, swap:bool=False)-> TriangleShape:
        r"""

        ![LineSchool](../zzz-media/images/LineSchool.png)

        ```python
        --8<-- "line_test.py:LineSchool"
        ``` 
        
        Parameters
        ----------
        swap

        Returns
        -------

        """
        an1, an2 = (math.pi/3, -math.pi/6) if swap else (math.pi/6, -math.pi/3)
        pta:Point = self.pa.rotation(an1, self.pb)
        ptb:Point = self.pb.rotation(an2, self.pa)

        pt = _intersection_ll( (self.pa, pta), (self.pb, ptb) )        
        if pt is None:
            raise LineError(Line.school, "the line is degenerate (its two points are (almost) identical)")
        return TriangleShape(self.pa, self.pb, pt)



    def half(self, swap:bool=False)-> TriangleShape:
        r"""
        ![LineHalf](../zzz-media/images/LineHalf.png)

        ```python
        --8<-- "line_test.py:LineHalf"
        ``` 


        Parameters
        ----------
        swap

        Returns
        -------

        """
        x = self.mid
        o, ccw = (self.pa, True) if swap else (self.pb, False)
        pt = rotate90(o, x, ccw=ccw)
        return TriangleShape(self.pa, self.pb, Point(pt.real, pt.imag))



    def two_angles(self, angle_a:float, angle_b:float, swap:bool=False)-> TriangleShape:
        r"""
        ![LineTwoAngles](../zzz-media/images/LineTwoAngles.png)

        ```python
        --8<-- "line_test.py:LineTwoAngles"
        ``` 

        Parameters
        ----------
        angle_a
        angle_b

        Returns
        -------

        """
        (alpha, beta) = (-angle_a, angle_b) if swap else (angle_a, -angle_b)
        pta = self.pa.rotation(alpha, self.pb)
        ptb = self.pb.rotation(beta, self.pa)
        pt = _intersection_ll( (self.pa, pta), (self.pb, ptb) )
        if pt is None:
            raise LineError(self.two_angles, "Cannot construct a triangle")
        return TriangleShape(self.pa, self.pb, pt)

    def s_x_s(self, d1:float, d2:float, swap:bool=False)-> TriangleShape:
        r"""
        ![LineSXS](../zzz-media/images/LineSXS.png)

        
        ```python
        --8<-- "line_test.py:LineSXS"
        ``` 

        Parameters
        ----------
        d1
        d2

        Returns
        -------

        """
        pta = self.pa + Point(d1, 0)
        ptb = self.pb + Point(d2, 0)
        i, j = _intersection_cc( (self.pa, pta), (self.pb, ptb) )
        an = get_angle_normalize(self.pa, self.pb, i)
        if an < 0: (i, j) = (j, i)
        if swap: return TriangleShape(self.pa, self.pb, j)
        return TriangleShape(self.pa, self.pb, i)

    def s_a_x(self, d:float, an:float, swap:bool=False)-> TriangleShape:
        r"""[tkz-elements:12.9.7]
        This method constructs a triangle from a given base (the line), a side length,
        and the angle between that side and the base.

        It corresponds to the classical SAS configuration (Side–Angle–Side).
        The side of length d is placed at the first point pa of the base,
        and the angle an (in degrees) is formed between this side and the base.

        If the optional argument ⟨”swap”⟩ is provided, the side and angle are instead applied from the second point pb,
        effectively mirroring the triangle across the base.

        ![LineSAX](../zzz-media/images/LineSAX.png)

        ```python
        --8<-- "line_test.py:LineSAX"
        ``` 
               
        Parameters
        ----------
        d:float
        an:float

        Returns
        -------

        """
        x = _report(self, d)
        phi = -an if swap else an
        pt = self.pa.rotation(phi, x)        
        return TriangleShape(self.pa, self.pb, pt)

    def  x_a_s(self, d:float, an:float, swap:bool=False)-> TriangleShape:
        r"""        
        ![LineXAS](../zzz-media/images/LineXAS.png)

        ```python
        --8<-- "line_test.py:LineXAS"
        ``` 
        """
        x = _report((self.pb, self.pa), d)
        phi = an if swap else -an
        pt = self.pb.rotation(phi, x)
        return TriangleShape(self.pa, self.pb, pt)

    def s_x_a(self, d:float, an:float, swap:bool=False) -> TriangleShape:
        r"""TODO:Doc!

        ![LineAXS](../zzz-media/images/LineAXS.png)

        ```python
        --8<-- "line_test.py:LineAXS"
        ``` 
        """
        return Line._angle_side(self, d, an, swap=swap)

    @classmethod
    def _angle_side(cls, l:LineLike, d:float, an:float, swap:bool)  -> TriangleShape:
        r"""
        """
        (pA, pB) = l
        x:Point = pB.rotation(-an, pA)
        y:Point = _report( (pA,pB) , d)
        intersections = _intersection_lc( (pB, x), (pA, y) )
        if len(intersections) == 0:
            raise LineError(Line._angle_side, "no solution for these data")
        if len(intersections)  == 1: # unique solution
            return TriangleShape(pA, pB, intersections[0])
        (u, v) = intersections
        if abs(pB - u) < abs(pB - v):
            (u, v) = (u, v)
        if swap :
            if (v - pB).modulus < EPSILON:
                raise LineError(Line._angle_side, "the second solution is a degenerate triangle")
            return TriangleShape(pA, pB, v)
        return TriangleShape(pA, pB, u)
        

    def  a_x_s(self, d:float, an:float, swap:bool=False)-> TriangleShape:
        r"""
        counterpart of [`s_x_a`][~.s_x_a]       

        ![LineAXS](../zzz-media/images/LineAXS.png)

        ```python
        --8<-- "line_test.py:LineAXS"
        ``` 
        """ 
        return Line._angle_side( (self.pb, self.pa), d, -an, swap=swap )
        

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
# --------------------------------------------
# above this line are not finish



    # #######################
    # Transformation
    # #######################


# below this line are done
# --------------------------------------------    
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

        ![LineProjection](../zzz-media/images/LineProjection.png)

        ```python
        --8<-- "line_test.py:LineProjection"
        ```

        """
        if isinstance(obj, Point):
            return _projection_p_on_l(self, obj)
        return [_projection_p_on_l(self, e) for e in obj]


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

        ![LineProjectionLL](../zzz-media/images/LineProjectionLL.png)

        ```python
        --8<-- "line_test.py:LineProjectionLL"
        ```

        """
        if isinstance(obj, Point):
            return _projection_parallel(self, l, obj)
        return [_projection_parallel(self, l, e) for e in obj]
            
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

        ![LineAffinityPoints](../zzz-media/images/LineAffinityPoints.png)

        ```python
        --8<-- "line_test.py:LineAffinityPoints"
        ```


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
        r"""[tkz-elements 12.13.4.]
        This method performs a translation based on the vector defined by the segment from pA to pB, 
        the two endpoints of the line.

        ![LineTranslation](../zzz-media/images/LineTranslation.png)

        ```python
        --8<-- "line_test.py:LineTranslation"
        ```

        """
        u = self.pb - self.pa
        def f(p:Point) -> Point:
            return _translation(u, p)
        if (isinstance(obj,Point)): return f(obj)
        points = [ f(p) for p in obj ] 
        if (isinstance(obj, PointSequence)):
            return type(obj)(*points)
        return points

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

        ![LineReflection](../zzz-media/images/LineReflection.png)

        ```python
        --8<-- "line_test.py:LineReflection"
        ```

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


def _is_equidistant(l:LineLike, p:Point) -> bool:
    a, b = l
    da = abs(a -p); db = abs(b-p)
    return abs(da - db) < EPSILON
