import cmath
import math
from numbers import Number

from .aux import DIGITS, EPSILON
from .matrix import Matrix


class Point(complex):

    """Complex number that also acts as a 2D-point.

    A point can be created by a pair of coordinate, or a complex number:

    ![Point Contructor](../zzz-media/images/PointConstructor.png)

    ```pycon
    >>> from manim import MathTable, Scene
    >>> from manim_euclid import Blueprint, render_manim_image
    >>> from euclid_geometry import Point
    >>> import manim as mn
    >>> # create points
    >>> pA = Point(1, 2)         # created from a pair of coordinates
    >>> pB = Point(1.5 + 1.5j)   # from a complex number
    >>> # define complex plan
    >>> grid = Blueprint.make_axis([0, 1.5], [0, 2.5])
    >>> def draw() -> Scene:
    ...     bp = Blueprint(grid, add_grid=True)
    ...     # Drawing
    ...     dA = bp.draw_point(pA)
    ...     dB = bp.draw_point(pB)
    ...     # Labeling
    ...     bp.add_tex_label(dA, "A", radius=0.5)
    ...     bp.add_tex_label(dB, "B", direction_deg=0, radius=0.25)
    ...     return bp.get_scene()
    >>> img = render_manim_image(draw, "PointConstructor")
    >>> img.is_file()
    True
    >>>
    ```

    Properties of a Point are:

    ```pycon
    >>> from euclid_geometry import Point
    >>> pA = Point(1, 2)
    >>> pA.type
    'Point'
    >>> pA.re # doctest: +NUMBER
    1.0
    >>> pA.im # doctest: +NUMBER
    2.0
    >>> pA.argument # doctest: +NUMBER
    1.1071487177940904
    >>> pA.modulus # doctest: +NUMBER
    2.2360
    >>>
    ```
    """

    __slots__ = ()

    @property
    def type(self):
        """String representation of the Class Point, always `Points`"""
        return "Point"

    @property
    def re(self):
        """Real part of the point. Anonyme for property `real`"""
        return self.real

    @property
    def im(self):
        """Imaginary part of the Point. Anonyme for property `img`"""
        return self.imag

    @property
    def argument(self):
        """Argument of the complex (angle in Radians)"""
        return cmath.phase(self)

    @property
    def modulus(self):
        """Distance of the Point to the origin"""
        return abs(self)

    @property
    def mtx(self):
        return Matrix(self)

    @classmethod
    def polar(cls, r: float, an:float)-> "Point":
        """A point can be created by given radius from origin and angle:
        ![Point.polar](../zzz-media/images/PointPolar.png)

        ```pycon
        >>> from manim import Scene
        >>> from euclid_geometry import Point
        >>> from manim_euclid import Blueprint, render_manim_image
        >>> import manim as mn
        >>> import math
        >>> # Construct
        >>> distance = 2; angle = math.pi / 4
        >>> pA = Point.polar(distance,  angle)
        >>> pB = Point.polar(distance, -angle)
        >>> pC = Point.polar(distance, 0)
        >>> grid = Blueprint.make_axis([0, 2], [-1.5, 1.5])
        >>> # draw
        >>> def draw() -> Scene:
        ...     bp = Blueprint(grid, add_grid=True)
        ...     dA = bp.draw_point(pA)
        ...     dB = bp.draw_point(pB)
        ...     dC = bp.draw_point(pC)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "PointPolar")
        >>> img.is_file()
        True
        >>>
        ```

        Parameters
        ----------
        r
            Radius from the origin
        an
            angle in radian

        Returns
        -------
        Point
            a new point
        """
        return cls(cmath.rect(r, an))

    @classmethod
    def polar_deg(cls,r:float, an:float)-> "Point":
        """A point can be created by given radius from origin and angle:

        ![Point.polar_deg](../zzz-media/images/PointPolarDeg.png)

        ```pycon
        >>> from manim import Scene
        >>> from euclid_geometry import Point
        >>> from manim_euclid import Blueprint, render_manim_image
        >>> import manim as mn
        >>> import math
        >>> distance = 2; angle = 30
        >>> pA = Point.polar_deg(distance,  angle)
        >>> pB = Point.polar_deg(distance, -angle)
        >>> pC = Point.polar_deg(distance, 0)
        >>> grid = Blueprint.make_axis([0, 2], [-1.5, 1.5])
        >>> def draw() -> Scene:
        ...     bp = Blueprint(grid, add_grid=True)
        ...     dA = bp.draw_point(pA)
        ...     dB = bp.draw_point(pB)
        ...     dC = bp.draw_point(pC)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "PointPolarDeg")
        >>> img.is_file()
        True
        >>>
        ```

        Parameters
        ----------
        r
            Radius from origin
        an
            angle in degrees

        Returns
        -------
        Point
            a new point
        """
        return cls(cmath.rect(r, math.radians(an)))
    pass

    def get(self):
        """returns the coordinates of the point:

        ```pycon
        >>> from euclid_geometry import Point
        >>> p = Point(1, 2)
        >>> p.get() # doctest: +NUMBER
        (1.0, 2.0)
        >>>
        ```

        Returns
        -------
        tuple[float,float]
        """
        return self.real, self.imag

    def north(self, d:float=1)-> "Point":
        """This method creates a new point located at a vertical distance from the given point,
        along the line passing through it and directed upward (toward the north).

        It is particularly useful when you want to construct a point
        offset by a specific distance above a reference point—for example,
        to place a label or construct a geometric configuration with a known height.

        The optional argument d represents the vertical distance.
        If omitted, a default value of 1 is used.

        ![Point North](../zzz-media/images/PointNorth.png)

        ```pycon
        >>> from euclid_geometry import Point
        >>> from manim_euclid import Blueprint, render_manim_image
        >>> # Construction
        >>> pO = Point(0, 0); pA = pO.east(); pAp = pO.east(1).north(1)
        >>> pB = pO.north(); pC = pO.west(); pD = pO.south()
        >>> def draw():
        ...     grid = Blueprint.make_axis([-1,1],[-1,1])
        ...     bp = Blueprint(grid, add_coordinates=False)
        ...     bp.draw_polygon(pA, pB, pC, pD)
        ...     bp.draw_points(pO, pA, pB, pC, pD, pAp)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "PointNorth")
        >>> img.is_file()
        True
        >>>
        ```
        """
        x,y = self.get()
        y += d
        return Point(x,y)


    def south(self, d:float=1)-> "Point":
        """
        See `.north()`


        Parameters
        ----------
        d

        Returns
        -------
        Point
        """
        x, y = self.get()
        y -= d
        return Point(x, y)

    def east(self, d:float=1)-> "Point":
        """
        See `.north()`

        Parameters
        ----------
        d

        Returns
        -------
        Point
        """
        x, y = self.get()
        x += d
        return Point(x, y)

    def west(self, d:float=1)-> "Point":
        """
        See Also `.north()`

        Parameters
        ----------
        d

        Returns
        -------

        """
        x, y = self.get()
        x -= d
        return Point(x, y)

    def normalize(self)-> "Point":
        """
        returns a new point located on the segment from the origin to the current point,
        at a distance of 1 from the origin.
        It is typically used to extract the direction of a vector and normalize its length to one.

        You can also use this method to construct a point at a fixed distance from another
        point along a given direction.

        ![Point Normalize](../zzz-media/images/PointNormalize.png)

        ```pycon
        >>> from euclid_geometry import Point
        >>> import manim as mn
        >>> from manim_euclid import Blueprint, render_manim_image
        >>> # Construction
        >>> pA = Point(0, 0); pB = Point(4, 3); pC = Point(1, 5)
        >>> pN = pB.normalize()
        >>> pU = pC.normalize_from(pB)
        >>> # draw
        >>> def draw():
        ...     grid = Blueprint.make_axis([0, 4], [0, 5])
        ...     bp = Blueprint(grid, add_coordinates=False)
        ...     bp.draw_line(pA, pB); bp.draw_line(pB, pC)
        ...     bp.draw_segment(pA, pB, stroke_color=mn.RED_E)
        ...     points_with_label = [(pA, "A"), (pB,"B"), (pC,"C"), (pN,"N"), (pU,"U")]
        ...     bp.draw_labeled_points(*points_with_label, direction_deg=-90, radius=0.25)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "PointNormalize")
        >>> img.is_file()
        True
        >>>
        ```


        Returns
        -------
        Point
        """
        d = self.modulus
        if d < EPSILON:
            raise PointError(Point.normalize, f"null vector (point too close to the origin)")
        return Point(self.re/d, self.im/d)

    def normalize_from(self, p:"Point")-> "Point":
        """See `.normalize`"""
        u = self - p
        d = u.modulus
        if d < EPSILON:
            raise PointError(Point.normalize_from, f"the two points are identical")
        return Point(u.re/d, u.im/d) + p

    def orthogonal(self, d:float|int=1)-> "Point":
        if d == 1:
            return Point(-self.im, self.re)
        if self.modulus < EPSILON:
            raise PointError(Point.orthogonal, "null vector, the direction is undefined")
        s = d/self.modulus
        return Point(-self.im * s, self.re * s)

    def at(self, z:"Point")-> "Point":
        return Point(self + z)

    def shift_orthogonal_to(self, pt:"Point", d:float)-> "Point":
        v = pt - self         # vector self -> pt
        n = v.orthogonal(d)   # normalized v
        return n.at(self)     # shift self

    def shift_collinear_to(self, pt:"Point", d:float)-> "Point":
        v = (pt - self).normalize()
        return self + v*d

    def __sub__(self, other)-> "Point":
        result = super().__sub__(other)
        if result is NotImplemented:
            return NotImplemented
        return type(self)(result)

    def __rsub__(self, other)-> "Point":
        result = super().__rsub__(other)
        if result is NotImplemented:
            return NotImplemented
        return type(self)(result)

    def __neg__(self)-> "Point":
        return type(self)(super().__neg__())


    def __matmul__(self, other:Number)-> float:
        """ dot product: `a @ b`

        Parameters
        ----------
        other

        Returns
        -------
        float
            dot product of two (vector)-Point
        """
        if not isinstance(other, Number):
            return NotImplemented
        o = complex(other)
        return self.real * o.real + self.imag * o.imag

    __rmatmul__ = __matmul__  # dot product is symmetric


    def __xor__(self, other)-> float:
        r""" cross product / determinant: `a ^ b`

        $$
        \begin{vmatrix} a_x & a_y \\ b_x & b_y \end{vmatrix}
        $$

        Parameters
        ----------
        other

        Returns
        -------
        float:

        """
        try:
            o = complex(other)
        except TypeError:
            return NotImplemented
        return self.real * o.imag - self.imag * o.real


class PointError(ValueError):
    def __init__(self, method, message, *args):
        super().__init__(message, *args)
        self.method = method

    def __str__(self):
        name = getattr(self.method, "__qualname__", str(self.method))
        return f"{name}: {super().__str__()}"