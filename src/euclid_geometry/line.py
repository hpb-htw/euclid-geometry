import math


from .aux import EPSILON, PointRelation, LineLineRelation
from .point import Point
from .circle import Circle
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


    def is_parallel(self, l: "Line")-> bool:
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
        l

        Returns
        -------

        """
        pa, pb = self.get()
        pc, pd = l.get()
        return is_parallel_(pa, pb, pc, pd)

    def is_orthogonal(self, l:"Line")-> bool:
        r"""

        ![LineIsOrthogonal](../zzz-media/images/LineIsOrthogonal.png)

        ```pycon
        >>> from euclid_geometry import Point, Line
        >>> from manim_euclid import Blueprint, render_manim_image
        >>> pA = Point(0, 0); pB = Point(0, 4)
        >>> lAB = Line(pA, pB)
        >>> pC = Point(5, 4)
        >>> lBC = Line(pB, pC)
        >>> lAB.is_orthogonal(lBC) # doctest: +SKIP
        True
        >>> pCenter = Point(2.5, 0); an = -math.pi / 6
        >>> lABp = pCenter.rotate(an, lAB)
        >>> lBCp = pCenter.rotate(an, lBC)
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
        l

        Returns
        -------

        """
        pA, pB = self.get()
        pC, pD = l.get()
        return is_orthogonal_(pA, pB, pC, pD)

    def position(self, object:"Point|Line|Circle", epsilon=EPSILON):
        r"""

        Parameters
        ----------
        object
        epsilon

        Returns
        -------

        """
        if isinstance(object, Point):
            return PointRelation.ON if line_on_(self.pa, self.pb, object, epsilon) else PointRelation.OUT
        elif isinstance(object, Line):
            return line_line_position_(self, object, epsilon)
        elif isinstance(object, Circle):
            raise ValueError("Line-Circle not supported for now")
        raise LineError(Line.position, "Unsupported object")

    def position_segment(self, pt:Point, epsilon:float=EPSILON):
        r"""

        Parameters
        ----------
        pt
        epsilon

        Returns
        -------

        """
        return PointRelation.ON if on_segment_(self.pa, self.pb, pt, epsilon) else PointRelation.OUT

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

def is_parallel_(pa: Point, pb:Point, pc:Point, pd:Point)-> bool:
    det = (pb - pa) ^ (pd - pc)
    return  abs(det) < EPSILON

def is_orthogonal_(pa, pb, pc, pd)-> bool:
    dot = (pb - pa) @ (pd - pc)
    return abs(dot) < EPSILON

def line_on_(a:Point, b:Point, pt:Point, epsilon:float)-> bool:
    return abs( (b - a) ^ (pt -a) ) < epsilon

def line_line_position_(l1:"Line", l2:"Line", epsilon:float):
    if is_parallel_(l1.pa, l1.pb, l2.pa, l2.pb):
        if line_on_(l1.pa, l1.pb, l2.pa, epsilon):
            return LineLineRelation.IDENTICAL
        else:
            return LineLineRelation.PARALLEL
    else:
        return LineLineRelation.INTERSECT

def on_segment_(a:Point, b:Point, pt:Point, epsilon:float)-> bool:
    return (pt - a).modulus + (pt - b).modulus - (b - a).modulus <= epsilon
