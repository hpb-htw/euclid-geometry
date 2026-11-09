import math

from .aux import EPSILON
from .point import Point
from .vector import Vector
from .mathtools import angle_normalize, is_linear_


class Line:
    def __init__(self, pa: Point, pb: Point):
        """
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

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> pa = Point(1, 1); pb = Point(5, 4)
        >>> lAB = Line(pa, pb)
        >>> pM = lAB.mid                # Midpoint
        >>> pw = lAB.west               # west point
        >>> pe = lAB.east               # east point
        >>> pn = lAB.north_pa           # north of pa
        >>> ps = lAB.south_pb           # south of pb
        >>> slope = lAB.slope           # slope
        >>> length = lAB.length          # length of segment [ab]
        >>>
        ```

        Parameters
        ----------
        pa
        pb
        """
        self._mid = (pa + pb) / 2
        self._north_pa = pa.rotate(math.pi / 2, pb)
        self._south_pa = pa.rotate(-math.pi / 2, pb)
        self._north_pb = pb.rotate(math.pi / 2, pa)
        self._south_pb = pb.rotate(-math.pi / 2, pa)
        self._west = pa.rotate(math.pi / 2, self._north_pa)
        self._east = pb.rotate(math.pi / 2, self._south_pb)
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

    def __getitem__(self, index: int) -> "Point":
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
        ```

        Parameters
        ----------
        pt

        Returns
        -------

        """
        return distance_(self.pa, self.pb, pt)
    pass

    def side_line(self, pt)-> int:
        """
        Check side of a point in relation with line. Usage:

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> from manim_euclid import Blueprint, render_manim_image
        >>> pA = Point(2,1); pB = Point(4, 3)
        >>> lAB = Line(pA, pB)
        >>> pointOn = Point(3, 2); pointLeft = Point(2,4); pointRight = Point(1,4)
        >>>
        ```


        Parameters
        ----------
        pt

        Returns
        -------
        0:
            Point on line
        1:
            Point on right side of vector (pa,pb)
        -1:
            Point on left side of vector (pa,pb)
        """
        det = (self.pa - self.pb) ^ (self.pa - pt)
        if math.abs(det) < EPSILON: return 0
        return 1 if (det > 0) else -1


    def is_parallel(self, l: "Line")-> bool:
        pass

    def is_orthogonal(self, l:"Line")-> bool:
        pass

    def position(self, object, epsilon=EPSILON):
        pass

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
