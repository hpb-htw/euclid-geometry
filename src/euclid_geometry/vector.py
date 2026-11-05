from numbers import Real

from .matrix import Matrix

from .point import Point

from .mathtools import *

class Vector:
    """
    represents a vector in 2D
    """

    def __init__(self, tail:complex, head:complex):
        """

        create a new Vector. Example

        ```python
        >>> import euclid_geometry as e
        >>> pA = e.Point(1, 2); pB = e.Point(3, 4.5)
        >>> v1 = e.Vector(pA, pB)
        >>> v1.dx, v1.dy
        (2.0, 2.5)
        >>>
        ```

        Parameters
        ----------
        head:
            head of vector

        tail:
            tail of vector
        """
        self._head = Point(head)
        self._tail = Point(tail)
        self._x = head.real - tail.real
        self._y = head.imag - tail.imag
        pass

    @property
    def head(self)-> Point:
        r"""
        The head of the vector

        ![Vector head](../zzz-media/images/VectorHead.png)

        ```python
        >>> from euclid_geometry import Point, Vector
        >>> from manim_euclid import Blueprint, render_manim_image
        >>> import manim as mn
        >>> pO = Point(0, 0)
        >>> pA = Point(0, 1)
        >>> pB = Point(3, 4)
        >>> pC = Point(1, 2)
        >>> pD = Point(2, 1)
        >>> u = Vector(pA, pB)
        >>> v = Vector(pC, pD)
        >>> w = u + v
        >>> w.head, w.tail
        ((4,3), (0,1))
        >>> def draw():
        ...     grid = Blueprint.make_axis([0, 3], [0, 4])
        ...     bp = Blueprint(grid)
        ...     bp.draw_labeled_vector(*u.get(), r"\vec{u}", direction_deg=0)
        ...     bp.draw_labeled_vector(*v.get(), r"\vec{v}", direction_deg=-90)
        ...     bp.draw_labeled_vector(*w.get(), r"\vec{w}", at=1)
        ...     bp.draw_vector(pB, w.head, stroke_color=mn.RED)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "VectorHead")
        >>> img.exists()
        True
        >>>
        ```

        Returns
        -------
        Point
            Head point of the vector
        """
        return self._head

    @property
    def tail(self)-> Point:
        """

        Returns
        -------
        Point
            Tail point of the vector

        """
        return self._tail

    @property
    def type(self)-> str:
        """
        With previous data:

        ```python
        >>> u.type # doctest: +SKIP
        'vector'
        ```

        Returns
        -------
        str
            the string `vector`
        """
        return "vector"

    @property
    def slope(self)-> float:
        """the slope of the line supporting a vector representative.
        Example:

        ```python
        >>> from euclid_geometry import DIGITS
        >>> import euclid_geometry as e
        >>> import math
        >>> pA = e.Point(-1, 0)
        >>> pB = e.Point(3, 3)
        >>> u = e.Vector(pA, pB)
        >>> d = math.degrees(u.slope)
        >>> print(f"{d:.{DIGITS}f}")
        36.870
        >>>
        ```

        Returns
        -------
        Number

        """
        return angle_normalize(self.z.argument)

    @property
    def dx(self):
        """ dx and dy return the x,y-coordinates of the vectors in the reference base.
        Example:

        ```python
        >>> import euclid_geometry as e
        >>> pA = e.Point(0, 1)
        >>> pB = e.Point(3, 4)
        >>> pC = e.Point(3, 2)
        >>> pD = e.Point(4, 1)
        >>> u = e.Vector(pA, pB)
        >>> v = e.Vector(pC, pD)
        >>> w = u + v
        >>> pE = w.head
        >>> dx,dy = w.dx,w.dy
        >>> print(f"({dx:.0g},{dy:.0g})")
        (4,2)
        >>>
        ```

        Returns
        -------
        Number
            x-coordinate
        """
        return self._x

    @property
    def dy(self)-> float:
        """ See dx

        Returns
        -------
        Number
            y-coordinate
        """
        return self._y

    @property
    def norm(self)-> float:
        """ the length of the segment between the two ends.
        Example:

        ```python
        >>> import euclid_geometry as e
        >>> pA = e.Point(-1, 0); pB = e.Point(3, 3)
        >>> u = e.Vector(pA, pB)
        >>> d = u.norm
        >>> print(f"d = {d:.1f}")
        d = 5.0
        >>>
        ```

        Returns
        -------
        Number
        """
        return abs(self.displacement)

    @property
    def mtx(self)-> Matrix:
        """ This involves associating a matrix in the form of a column vector with the vector under consideration.
        Example:

        ```python
        >>> import euclid_geometry as e
        >>> pO = e.Point(0, 0)
        >>> pI = e.Point(2, 1)
        >>> u = e.Vector(pO, pI)
        >>> m = u.mtx
        >>> print(m)
        [[0], [2+1j]]
        >>> mt = u.mtx.transpose()
        >>> print(mt)
        [[0, 2+1j]]
        >>>
        ```

        Returns
        -------
        Matrix
            a column matrix/vector
        """
        return Matrix([[self.tail], [self.head]])
        pass

    @property
    def z(self)-> Point:
        """ the Point with same coordinates of this vector
        Example:

        ```python
        >>> import euclid_geometry as e
        >>> pA = e.Point(1, 1)
        >>> pB = e.Point(2, -1)
        >>> pC = e.Point(0, 1)
        >>> pD = e.Point(3, 2)
        >>> u = e.Vector(pA, pB)
        >>> v = e.Vector(pC, pD)
        >>> n = u.z ^ v.z   # det( [[u.x, u.y],[v.x v.y]] )
        >>> print(n)
        7.0
        >>> m = u.z @ v.z   # dot-product, like numpy
        >>> print(m)
        1.0
        >>>
        ```

        Returns
        -------
        Point
        """
        return Point(self.displacement)

    def get(self)-> "tuple[Point,Point]":
        """

        Returns
        -------
        tuple[Point,Point]:
            tail,head of the vector
        """
        return self._tail, self._head

    def __add__(self, other:"Vector")-> "Vector":
        r""" Vector addition. This method does not modify `self` and `other`.
        Example:

        ```python
        >>> import euclid_geometry as e
        >>> pA = e.Point(0, 1)
        >>> pB = e.Point(3, 4)
        >>> pC = e.Point(3, 2)
        >>> pD = e.Point(4, 1)
        >>> u = e.Vector(pA, pB)
        >>> v = e.Vector(pC, pD)
        >>> w = u + v
        >>> w.head
        (4,3)
        >>>
        ```

        Parameters
        ----------
        other

        Returns
        -------
        Vector
            result of self + other
        """
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.tail, self.head + other.displacement)

    def __sub__(self, other: "Vector")-> "Vector":
        r""" Vector subtraction. This method does not modify `self` and `other`.
        Example:

        ```python
        >>> import euclid_geometry as e
        >>> pA = e.Point(0, 1)
        >>> pB = e.Point(3, 4)
        >>> pC = e.Point(3, 2)
        >>> pD = e.Point(4, 1)
        >>> u = e.Vector(pA, pB)
        >>> v = e.Vector(pC, pD)
        >>> w = u + v
        >>> w.head
        (4,3)
        >>>
        ```

        Parameters
        ----------
        other

        Returns
        -------
        Vector
            result of self - other
        """
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.tail, self.head - other.displacement)

    def __mul__(self, k:float) -> "Vector":
        """performs scala multiplication. This method does not modify `self`."""
        if not isinstance(k, Real):
            return NotImplemented
        return Vector(self.tail, self.tail + k * self.displacement)


    __rmul__ = __mul__ # Scala multiplication is commutative.

    def __neg__(self)-> "Vector":
        return self * -1

    def __truediv__(self, k:float) -> "Vector":
        if not isinstance(k, Real):
            return NotImplemented
        return Vector(self.tail, self.tail + self.displacement / k)


    # other methods and properties
    @property
    def displacement(self)-> "Point":
        """
        returns a Point which has same coordinate with this vector.

        Returns
        -------

        """
        return self._head - self._tail
    pass