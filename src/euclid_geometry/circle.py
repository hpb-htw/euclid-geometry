from src.euclid_geometry.intersection import intersection_lc
from euclid_geometry.line_fn import ortho_from
from typing import Callable, override, overload, Sequence
import math
from enum import Enum

from .aux import EPSILON, TAU, is_zero, ShapeError
from .point import Point, PointPosition, PointSequence, point
from .line import Line

from .mathtools import(
    get_angle_normalize, barycenter
)


from .circle_fn import (
    CircleRelation,
    LineCircleRelation,
    _position_lc, _circles_position,
    _antipode, _intersection_cc, _tangent_points_from,
    _lines_secant_circle, _lines_parallel_circle,
    _radical_center, _radical_center3, _radical_axis, _inversion
)

class Circle:
    def __init__(self, center:Point, through:Point):
        r"""Create a circle given by its center and a point in which it runs through.

        ![CircleConstructor](../zzz-media/images/CircleConstructor.png)

        Parameters
        ----------
        center
        through
        """
        self._c = center
        self._t = through
        self._ct = Line(self._c, self._t)
        self._opp = Point(_antipode(center, through))
        self._radius = self.ct.length
        self._diameter = 2*self._radius
        self._south = self._c - Point(0, self._radius)
        self._north = self._c + Point(0, self._radius)
        self._east = self._c + Point(self._radius, 0)
        self._west = self._c - Point(self._radius, 0)
        self._perimeter = TAU * self._radius
        self._area = math.pi*self._radius*self._radius


    @property
    def type(self):
        """S. [Constructor][euclid_geometry.Circle.__init__]"""
        return "circle"

    @property
    def pc(self) -> Point:
        """Center of the circle. 
        S. [Constructor][euclid_geometry.Circle.__init__]"""
        return self._c

    @property
    def pt(self) -> Point:
        """Point, through which runs the circle.
        S. [Constructor][euclid_geometry.Circle.__init__]
        """
        return self._t

    @property
    def radius(self) -> float:
        """S. [Constructor][euclid_geometry.Circle.__init__]"""
        return self._radius

    @property
    def diameter(self) -> float:
        """S. [Constructor][euclid_geometry.Circle.__init__]"""
        return self._diameter

    @property
    def opp(self) -> Point:
        """The opposite point of the pt. 
        S. [Constructor][euclid_geometry.Circle.__init__]"""
        return self._opp

    @property
    def ct(self) -> Line:
        """the line which runs though center anf through point,
        S. [Constructor][euclid_geometry.Circle.__init__]"""
        return  self._ct

    @property
    def perimeter(self) -> float:
        """S. [Constructor][euclid_geometry.Circle.__init__]"""
        return self._perimeter

    @property
    def area(self) -> float:
        """S. [Constructor][euclid_geometry.Circle.__init__]"""
        return self._area

    @property
    def north(self) -> Point:
        """S. [Constructor][euclid_geometry.Circle.__init__]"""
        return self._north

    @property
    def south(self) -> Point:
        """S. [Constructor][euclid_geometry.Circle.__init__]"""
        return self._south

    @property
    def east(self) -> Point:
        """S. [Constructor][euclid_geometry.Circle.__init__]"""
        return self._east

    @property
    def west(self) -> Point:
        return self._west

    # <PointSequence Interface>
    def __getitem__(self, index: int) -> Point:
        if index == 0: return self.pc
        if index == 1: return self.pt
        raise IndexError("Index must be 0 or 1")

    def __len__(self) -> int:
        return 2

    def affine(self, f:Callable[[Point],Point], 
                    name:str, 
                    similar:bool, 
                    degenerate:bool) -> PointSequence:
        """This method is for now just a dummy implement.
        It returns a copy of this circle.

        Parameters
        ----------
        f : _type_
            _description_
        name : str
            _description_
        similar : bool
            _description_
        degenerate : bool
            _description_

        Returns
        -------
        PointSequence
            _description_
        """
        return Circle(self.pc, self.pt)
    # </PointSequence Interface>
    
    def get(self) -> tuple[Point, Point]:
        """returns the tuple(center, through-point) of this circle

        Returns
        -------
        tuple[Point, Point]
            pc and pt
        """
        return self.pc, self.pt


    def is_tangent(self, l:Line)-> bool:
        r"""
        This method checks whether a given line is tangent to the circle. It returns a boolean value:

            * true if the line is tangent,
            * and false otherwise.

        Parameters
        ----------
        l

        Returns
        -------

        """
        return _position_lc(l, self) == LineCircleRelation.TANGENT

    def is_secant(self, l:Line):
        r"""
        S. `is_tangent`

        Parameters
        ----------
        l

        Returns
        -------

        """
        return _position_lc(l, self) == LineCircleRelation.SECANT

    def is_disjoint(self, l:Line)-> bool:
        r"""
        S. `is_tangent`

        Parameters
        ----------
        l

        Returns
        -------

        """
        return _position_lc(l, self) == LineCircleRelation.DISJOIN


    # ####################
    # method return a number
    # ####################
    def power(self, pt:Point)-> float:
        r"""
        [tkz-elements:13.3.4] The power method computes the power of a point with respect to the given circle. It is defined as:

        \[
            power(P) = OP^2 - r^2
        \]

        Parameters
        ----------
        pt

        Returns
        -------
        float
        """
        d = abs(self._c - pt)
        return d**2 - self.radius**2

    # ################
    # result is an Enum
    # ################
    def position(self, pt:Point, eps:float=EPSILON)-> PointPosition:
        r"""
        classifies the position of a point relative to this circle.
        
        Parameters
        ----------
        pt

        Returns
        -------
        PointPosition:
            * `ON`: Point on the circle
            * `IN`: Point inside the disk bounded by circle but not on circle
            * `OUT`: Point outside the disk bounded by circle but not on circle
        """
        d = abs(pt - self._c)
        if is_zero(d - self._radius, eps):
            return PointPosition.ON
        elif d < self._radius :
            return PointPosition.IN
        return PointPosition.OUT

    def lines_position(self, 
            l1:Line, l2:Line, 
            parallel:bool=False) -> tuple[int, ...]:
        r"""
        [tkz-elements:13.3.8]
        This method determines the relative position of a circle with respect to two lines. 
        It analyzes which angular or strip sectors are touched by the circle depending on 
        whether the lines are parallel or secant. 

        The result is returned as a list of integers (=sectors) corresponding to the sectors intersected 
        by the circle.

        Return value: a tuple of 4 integers representing the indices of the sectors touched 
        by the circle.

        * For secant lines:
            * sectors are numbered counterclockwise from the first line to the second: 1, 2, 3, 4;
            * for example, 
                * [1] means the circle is entirely inside the first sector, and 
                * [4, 1, 2] means the circle touches three adjacent sectors.
        * For parallel lines:
            * sectors are numbered as: 
                * 1 -- between the lines, 
                * 2 -- outside on the side of L1, 
                * 3 -- outside on the side of L2;
            * examples: 
                * [1] → circle entirely between the lines; 
                * [1,2] → tangent to L1; 
                * [1,2,3] → circle large enough to cross both lines.

        Remarks:
            * The classification is purely geometric and does not compute intersection points.
            * The tolerance tkz.epsilon is used to handle numerical approximations in tangency detection.
        """
        a, b = l1.get()
        c, d = l2.get()
        o, r = (self.pc, self.radius)
        if parallel or l1.is_parallel(l2):
            return _lines_parallel_circle(o, r, l1, l2)
        return _lines_secant_circle(o, r, l1, l2)

    
    def relation(self, other:Circle, epsilon:float=EPSILON)-> CircleRelation:
        r"""classifies relation of this circle to other circle
        """
        return _circles_position(self.pc, self.radius, other.pc, other.radius, epsilon)

    # TODO: remove this alias
    circle_position = relation


    

    #---------------------
    # methods return a Point
    # ---------------------
    def antipode(self, pt:Point):
        r"""

        

        Parameters
        ----------
        pt

        Returns
        -------

        """
        return 2*self.pc - pt

    def midarc(self, pa:Point, pb:Point)-> Point:
        r"""

        
        Parameters
        ----------
        pA
        pB

        Returns
        -------

        """
        phi = 0.5 * get_angle_normalize(self.pc, pa, pb)
        return self.pc.rotation(phi, pa)

    def point(self, ration:float, 
                    pt:Point|None=None,
                    eps:float=EPSILON)-> Point:
        r"""

        Parameters
        ----------
        ration
        pt

        Returns
        -------

        """
        phi = TAU*ration
        A = pt or self.pt
        if self.position(A, eps) != PointPosition.ON:
            raise ShapeError(Circle.point, f"Point pt = {pt} s not on the circle")
        return self._c.rotation(phi, A)


    @overload
    def _inversion(self, obj:Point) -> Point: ...

    @overload
    def _inversion(self, obj:Line) -> Line|Circle:...

    def _inversion(self, obj:Point|Line|Circle) -> Point|Line|Circle:
        r"""Inversion in the circle self. Each argument may be a point, a line
        or a circle; a line or a circle may be sent to a circle or a line.

        Parameters
        ----------
        obj : 
            

        Returns
        -------
        Point:
        PointSequence:
        """
        if isinstance(obj,Point):
            return _inversion(self, obj)
        if isinstance(obj,Line):
            return self._inversion_l(obj)
        if isinstance(obj, Circle):
            return self._inversion_c(obj)
        raise ValueError("Unknown type, expected Point, Line, or Circle, got " + obj.__class__)
        

    def _inversion_l(self, l:Line) -> Line|Circle:
        if l.position(self.pc) == PointPosition.ON:
            return l
        p = l.projection(self.pc)
        q = self._inversion(p)
        return Circle( point.midpoint(self.pc, q), q )

    def _inversion_c(self, c:Circle) -> Line|Circle:
        if c.position(self.pc) == PointPosition.ON:
            p = c.antipode(self.pc)
            q = _inversion(self, p)
            x = ortho_from( q, (self.pc, p) )
            y = ortho_from( q, (q, self.pc) )
            return Line(x, y)
        x, y = intersection_lc( (self.pc, c.pc), (c.pc, c.pt) )
        X = _inversion( self, x )
        Y = _inversion( self, y )
        return Circle(point.midpoint(X, Y), X)


    def inversion_neg(self, obj) -> Point:
        r"""_summary_

        Parameters
        ----------
        obj : _type_
            _description_

        Returns
        -------
        Point
            _description_
        """
        return

    def internal_similitude(self, c:Circle)-> Point:
        r"""

        Parameters
        ----------
        c

        Returns
        -------

        """
        return Point( barycenter( (c.pc, self.radius), (self.pc, c.radius) ) )

    def external_similitude(self, c:Circle)-> Point:
        r"""   

        Parameters
        ----------
        c

        Returns
        -------

        """
        if abs(self.radius - c.radius) < EPSILON:
            raise ShapeError(Circle.external_similitude, "the radii are equal, the external center of similitude is at infinity")
        return Point( barycenter( (c.pc, self.radius), (self.pc, -c.radius) ) )

    def radical_center(self, c1: Circle, c2: Circle | None = None):
        if c2 is None:
            if self.radius > c1.radius:
                return _radical_center(self, c1)
            return _radical_center(c1, self)
        return _radical_center3(self, c1, c2)

    def pole(self, L: Line, eps: float = EPSILON) -> tuple[Point|None,str]:
        O = self.pc
        R = self.radius

        # 1) H = projection of O on L
        H = L.projection(O)
        if H is None:
            return None, "NO_PROJECTION"  # pathological case

        # 2) If L passes through O -> pole at infinity (direction orthogonal to L)
        if abs(O - H) < eps:
            return None, "INFINITE"  # the pole is at infinity

        # 3) P = inverse of H in the circle (center O, radius R)
        #     OP * OH = R^2, P on the ray OH
        P = self._inversion(H)
        return (P, "")


    # method return a sequence of points
    # ##################################
    # TODO: move to intersection.py
    def intersect(self, other:"Circle") -> tuple[Point, ...]:
        return None

    pass

    # method return a Line
    ######################
    def radical_axis(self, other:"Circle") -> Line:
        return Line( *_radical_axis(self, other) )

    def tangent_at(self, pt:Point) -> Line:
        return None

    def tangent_from(self, pt:Point) -> tuple[Line, Line]:
        r"""computes the two tangents from a point external to this circle.

        Parameters
        ----------
        pt : Point
            _description_

        Returns
        -------
        tuple[Line, Line]
            * a pair of lines            
        """
        if self.position(pt) == PointPosition.OUT:
            t = _tangent_points_from(self, pt)
            return Line(pt, t[0]), Line(pt, t[1])
        else:
            raise ShapeError(Circle.tangent_from, "The point is not outside of the circle disk")
        

    def tangent_parallel(self, l:Line) -> Line:
        return None

    def common_tangent(self, other) -> Line:
        return None

    def polar(self) -> Line:
        return

    # methods return a Circle
    #########################
    def orthogonal_from(self, pt:Point) -> Circle:
        if abs(self.pc - pt) < self.radius:
            raise ShapeError(Circle.orthogonal_from, "the point must lie outside the circle")
        t1, t2 = _tangent_points_from(self, pt)
        return Circle(pt, t1)

    def orthogonal_through(pa:Point, pb:Point) -> Circle:
        return 

    def midcircle(self, c:Circle) -> Circle:
        return 

    def radical_circle(self, c1:Circle, c2:Circle|None=None) -> Circle:
        rc = self.radical_center(c1, c2)
        if c2 is None:
            return self.orthogonal_from(rc)
        return c1.orthogonal_from(rc)


############################
# Public API of this module
############################
class circle:
    """class with only static method to make a namespace for functions
    """
    
    @staticmethod
    def through(c:Point, r:float, d:float=0)-> tuple[Point,Point]:
        r"""[tkz-elements:13.2.2]
        Constructs a circle based on:

        * a center point,
        * a radius (positive real),
        * an optional angle (in radians) specifying the position of the point on the circumference.


        Parameters
        ----------
        c
            center
        r
            radius
        d
            direction in radian

        Returns
        -------

        """
        if d == 0:
            pt = c + Point(r, 0)
        else:
            x = r*math.cos(d); y = r*math.sin(d)
            pt = c + Point(x, y)
        return c, pt
        
    @staticmethod
    def diameter(pa:Point, pb:Point, swap=False, theta:float|None=None) -> tuple[Point,Point]:
        r"""[tkz-elements:13.2.2]
        Constructs a circle using two diametrically opposed points. The function returns:

        * the midpoint of [AB] as the center,
        * one of the two points as the through point.


        Parameters
        ----------
        pa : Point
            _description_
        pb : Point
            _description_
        swap : bool
            _description_

        Returns
        -------
        tuple[Point,Point]
            Tuple of (center, through)
        """
        center = point.midpoint(pa, pb)
        if swap: return center, pa
        if theta is not None:
            length = abs(pb - pa)
            u = (pb - pa) / length
            rotated = point.polar( length/2, theta )
            return center, center + rotated*u 
        return center, pb




