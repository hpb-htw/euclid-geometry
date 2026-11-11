import math


from .aux import EPSILON
from .point import Point
from .vector import Vector
from .mathtools import angle_normalize, is_linear_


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
        Check side of a point in relation with line.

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

    def where_on_line(self, pt:Point):
        pass


class LineError(ValueError):
    def __init__(self, method, message, *args):
        super().__init__(message, *args)
        self.method = method

    def __str__(self):
        name = getattr(self.method, "__qualname__", str(self.method))
        return f"{name}: {super().__str__()}"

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


