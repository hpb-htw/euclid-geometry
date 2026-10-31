import cmath
import math
from numbers import Number


class Point(complex):
    """Complex number that also acts as a 2D-point.

    A point can be created by a pair of coordinate, or a complex number:

    ```pycon
    >>> from manim import MathTable
    >>> from manim_euclid import Blueprint, render_manim_image
    >>> from euclid_geometry import Point
    >>> import manim as mn
    >>> # create a point
    >>> pA = Point(1, 2)         # created from a pair of coordinates
    >>> pB = Point(0.5 + 1.5j)   # from a complex number
    >>> # define complex plan
    >>> grid = Blueprint.make_axis([0, 1.5], [0, 2.5])
    >>> class PointConstructor(mn.Scene):
    ...     def construct(self) -> None:
    ...         bp = Blueprint(self, grid)
    ...         self.add(grid)
    ...         # Drawing
    ...         dA = bp.draw_point(pA)
    ...         dB = bp.draw_point(pB)
    ...         # Labeling
    ...         lA = mn.MathTex("A").next_to(dA, mn.UP)
    ...         self.add(lA)
    ...         lB = mn.MathTex("B").next_to(dB, mn.RIGHT)
    ...         self.add(lB)
    >>> img = render_manim_image(PointConstructor)
    >>> img.is_file()
    True
    >>>
    ```

    ![Point Contructor](../zzz-media/images/PointConstructor.png)
    """
    __slots__ = ()

    @classmethod
    def polar(cls, r: float, an:float)-> "Point":
        """A point can be created by given radius from origin and angle:

        ```pycon
        >>> from euclid_geometry import Point
        >>> from manim_euclid import Blueprint, render_manim_image
        >>> import manim as mn
        >>> import math
        >>> distance = 2; angle = math.pi / 4
        >>> pA = Point.polar(distance,  angle)
        >>> pB = Point.polar(distance, -angle)
        >>> pC = Point.polar(distance, 0)
        >>> grid = Blueprint.make_axis([0, 2], [-1.5, 1.5])
        >>> class PointPolar(mn.Scene):
        ...     def construct(self) -> None:
        ...         bp = Blueprint(self, grid)
        ...         self.add(grid)
        ...         dA = bp.draw_point(pA)
        ...         dB = bp.draw_point(pB)
        ...         dC = bp.draw_point(pC)
        >>> img = render_manim_image(PointPolar)
        >>> img.is_file()
        True
        >>>
        ```

        ![Point.polar](../zzz-media/images/PointPolar.png)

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

        ```pycon
        >>> from euclid_geometry import Point
        >>> from manim_euclid import Blueprint, render_manim_image
        >>> import manim as mn
        >>> import math
        >>> distance = 2; angle = 30
        >>> pA = Point.polar_deg(distance,  angle)
        >>> pB = Point.polar_deg(distance, -angle)
        >>> pC = Point.polar_deg(distance, 0)
        >>> grid = Blueprint.make_axis([0, 2], [-1.5, 1.5])
        >>> class PointPolarDeg(mn.Scene):
        ...     def construct(self) -> None:
        ...         bp = Blueprint(self, grid)
        ...         self.add(grid)
        ...         dA = bp.draw_point(pA)
        ...         dB = bp.draw_point(pB)
        ...         dC = bp.draw_point(pC)
        >>> img = render_manim_image(PointPolarDeg)
        >>> img.is_file()
        True
        >>>
        ```

        ![Point.polar_deg](../zzz-media/images/PointPolarDeg.png)

        Parameters
        ----------
        r
            Radius from origin
        an
            angle in degrees

        Returns
        -------

        """
        return cls(cmath.rect(r, math.radians(an)))
    pass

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
