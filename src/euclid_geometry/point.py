import cmath
import math
from enum import Enum
from numbers import Number
from typing import Any, Protocol, Sequence, Callable, runtime_checkable, overload

from .aux import DIGITS, EPSILON, is_zero
from .matrix import Matrix

@runtime_checkable
class PointSequence(Protocol):
    """Each geometry type should implement this protocol.
    """
    def __init__(self, base: "Point|PointSequence"): ...
    def __getitem__(self, index: int) -> "Point": ...
    def __len__(self) -> int: ...
    def affine(self, f:Callable[[Point],Point], name:str, similar:bool, degenerate:bool) -> PointSequence: ...

class Point(complex):

    """A point in `euclid_geometry` is a complex number that also acts as a 2D-point.

    A point can be created by a pair of coordinate, or a complex number:

    <video controls 
            poster="../../zzz-media/images/PointConstructor.png"
            width="100%">
            <source src="../zzz-media/videos/2160p30/PointConstructor.mp4" type="video/mp4">
        </video>

    ```python
    --8<-- "point_test.py:PointConstructor"
    ```

    Properties of a Point are:
    
    ```python
    --8<-- "point_test.py:PointProperties"
    ```
    
    """

    __slots__ = ()

    @property
    def type(self):
        """String representation of the Class Point, always `Points`"""
        return "Point"

    @property
    def argument(self) -> float:
        """Argument of the complex (angle in Radians)"""
        return cmath.phase(self)

    @property
    def modulus(self) -> float:
        """Distance of the Point to the origin"""
        return abs(self)

    @property
    def mtx(self)-> Matrix:
        """
        convert the point in a column matrix

        Returns
        -------
        Matrix
            the matrix
        """
        return Matrix([[self.real],[self.imag]])  # ty: ignore[invalid-argument-type]

    @classmethod
    def polar(cls, r: float, an:float)-> "Point":
        """A point can be created by given radius from origin and angle:

        <video controls 
            poster="../../zzz-media/images/PointPolar.png"
            width="100%">
            <source src="../zzz-media/videos/2160p30/PointPolar.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "point_test.py:PointPolar"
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

        <video controls 
            poster="../../zzz-media/images/PointPolarDegree.png"
            width="100%">
            <source src="../zzz-media/videos/2160p30/PointPolarDegree.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "point_test.py:PointPolarDegree"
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

    def get(self) -> tuple[float,float]:
        """returns the coordinates of the point:

        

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

        <video controls 
            poster="../../zzz-media/images/PointNorth.png"
            width="100%">
            <source src="../zzz-media/videos/2160p30/PointNorth.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "point_test.py:PointNorth"
        ```

        """
        x,y = self.get()
        y += d
        return Point(x,y)
    
    def south(self, d:float=1)-> "Point":
        """
        See [`Point.north`][euclid_geometry.Point.north]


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
        See [`Point.north`][euclid_geometry.Point.north]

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
        See [`Point.north`][euclid_geometry.Point.north]

        Parameters
        ----------
        d

        Returns
        -------
        Point
            the east point
        """
        x, y = self.get()
        x -= d
        return Point(x, y)

    def identity(self, other:object):
        r"""
        A point is considered to be identity to other point if the euclidian distance from this point
        to other point is less than EPSILON.

        ```python
        --8<-- "point_test.py:PointIdentity"
        ```

        Parameters
        ----------
        other

        Returns
        -------

        """
        #d = other - self
        #return abs(d) < EPSILON
        return self == other

    def normalize(self)-> "Point":
        """
        returns a new point located on the segment from the origin to the current point,
        at a distance of 1 from the origin.
        It is typically used to extract the direction of a vector and normalize its length to one.

        You can also use this method to construct a point at a fixed distance from another
        point along a given direction.

        ![PointNormalize](../zzz-media/images/PointNormalize.png)

        ```python
        --8<-- "point_test.py:PointNormalize"
        ```
        
        ```python
        --8<-- "point_test.py:NormalZeroPoint"
        ```
        
        ```python
        --8<-- "point_test.py:NormalIdenticalPoints"
        ```



        Returns
        -------
        Point
        """
        d = self.modulus
        if d < EPSILON:
            raise PointError(Point.normalize, f"null vector (point too close to the origin)")
        return Point(self.real/d, self.imag/d)

    def normalize_from(self, p:"Point")-> "Point":
        """See [`Point.normalize`][euclid_geometry.Point.normalize]
        """
        u = self - p
        d = u.modulus
        if d < EPSILON:
            raise PointError(Point.normalize_from, f"the two points are identical")
        return Point(u.real/d, u.imag/d) + p
        

    def orthogonal(self, d:float|int|None=None)-> "Point":
        r"""
        [tkz-elements:11.3.7]
        Let $O$ be the origin of the plane, and let $A$ be a point distinct from $O$.
        This method constructs a new point $B$ such that the vectors $\overrightarrow{OB}$ and $\overrightarrow{OA}$ are orthogonal:

        \[
        \overrightarrow{OB} \perp \overrightarrow{OA}
        \]

        By default, the point $B$ is chosen so that $|OB| = |OA|$.
        If the optional argument d is provided, then the point is constructed so that $|OB| = d$.

        <video controls 
            poster="../../zzz-media/images/PointOrthogonal.png"
            width="100%">
            <source src="../zzz-media/videos/2160p30/PointOrthogonal.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "point_test.py:PointOrthogonal"
        ```
        

        

        Points next to Origin or the origin cause error:

        ```python
        --8<-- "point_test.py:PointOrthogonalNullVector"
        ```

        Parameters
        ----------
        d

        Returns
        -------
        Point:
        """
        if d is None:
            return Point(-self.imag, self.real)
        if self.modulus < EPSILON:
            raise PointError(Point.orthogonal, "null vector, the direction is undefined")
        s = d/self.modulus
        return Point(-self.imag * s, self.real * s)

# work in progress
    def at(self, pC: "Point")-> "Point":
        """Given a point A, this method
        creates a new Point B which is a translation of Point A along vector (O,C).

        <video controls 
            poster="../../zzz-media/images/PointAtEasy.png"
            width="100%">
            <source src="../zzz-media/videos/2160p30/PointAtEasy.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "point_test.py:PointAtEasy"
        ```


        Example in [tkz-element:11.3.8]

        <video controls 
            poster="../../zzz-media/images/PointAt.png"
            width="100%">
            <source src="../zzz-media/videos/2160p30/PointAt.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "point_test.py:PointAt"
        ```

        Parameters
        ----------
        pC

        Returns
        -------
        Point
        """
        return Point(self + pC)

    def shift_orthogonal_to(self, pt:"Point", distance:float)-> "Point":
        """ [tkz-elements:11.3.10]
        This method returns the point obtained by shifting the current point A
        in the direction orthogonal to the line (AB), at a signed distance dist.
        A positive distance corresponds to a rotation of the vector 𝐴𝐵 ⃗⃗⃗⃗⃗⃗⃗⃗  by +90°
        around the point A, while a negative distance corresponds to −90°.

        <video controls 
            poster="../../zzz-media/images/PointShiftOrthogonalEasy.png"
            width="100%">
            <source src="../zzz-media/videos/2160p30/PointShiftOrthogonalEasy.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "point_test.py:PointShiftOrthogonalEasy"
        ```


        

        """
        v = pt - self                # vector self -> pt
        n = v.orthogonal(distance)   # normalized v
        return n.at(self)            # shift self

    def shift_collinear_to(self, pt:"Point", d:float)-> "Point":
        """[tkz-element:11.3.11]
        returns the point obtained by shifting the current point A in the
        same direction that line (AB), at a signed distance dist.

        <video controls 
            poster="../../zzz-media/images/PointShiftCollinearTo.png"
            width="100%">
            <source src="../zzz-media/videos/2160p30/PointShiftCollinearTo.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "point_test.py:PointShiftCollinearTo"
        ```

        Parameters
        ----------
        pt:
            Point to be shifted
        d:
            distance

        Returns
        -------
        Point:
            a new point
        """
        v = (pt - self).normalize()
        return self + v*d

    @overload
    def rotation(self, an:float, object:"Point") -> "Point": ...
    @overload
    def rotation(self, an:float, object:"PointSequence|Sequence[Point]") -> "list[Point]": ...
    def rotation(self, an:float, object:"Point|PointSequence|Sequence[Point]") -> "Point|list[Point]":
        """
        rotates a point around this point about the given angle (Radians).

        <video controls 
            poster="../../zzz-media/images/PointRotation.png"
            width="100%">
            <source src="../zzz-media/videos/2160p30/PointRotation.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "point_test.py:PointRotation"
        ```


        Parameters
        ----------
        an:
            signed rotate angle in radians

        object:
            object to be rotated

        Returns
        -------
        Object:
            same type as type of object
        """
        if isinstance(object, Point):
            return _rotate_point(self, an, object)
        else:
            return [_rotate_point(self, an, p) for p in object]
            


    def __add__(self, other)-> "Point":
        """
        Arithmetic Addition of two complex numbers

        ```pycon
        >>> from euclid_geometry import Point
        >>> pA = Point(-1, 2); pB = Point(1, 3)
        >>> pC = pA + pB
        >>> pC.get() # pytest: +NUMBER
        (0.0, 5.0)
        >>> type(pC).__name__
        'Point'
        >>> pD = 1.5 + pA
        >>> pD.get() # pytest: +NUMBER
        (0.5, 2.0)
        >>> type(pD).__name__
        'Point'
        >>>
        ```

        """
        result = complex.__add__(self, other)
        if result is NotImplemented:
            return NotImplemented
        return Point(result)

    def __radd__(self, other)-> "Point":
        result = complex.__radd__(self, other)
        if result is NotImplemented:
            return NotImplemented
        return Point(result)


    def __sub__(self, other)-> "Point":
        """
        Usage:

        ```pycon
        >>> pA = Point(5, 4)
        >>> pB = Point(2, -1)
        >>> pC = pA - pB
        >>> pC.get()
        (3.0, 5.0)
        >>>
        ```
        """
        result = complex.__sub__(self, other)
        if result is NotImplemented:
            return NotImplemented
        return Point(result)

    def __rsub__(self, other)-> "Point":
        result = complex.__rsub__(self, other)
        if result is NotImplemented:
            return NotImplemented
        return Point(result)

    def __mul__(self, other)-> "Point":
        """Complex multiplication:

        ```pycon
        >>> pA = Point(3 , 5); pB = Point(1, 6)
        >>> pC = pA * pB # complex * complex
        >>> pC.get()
        (-27.0, 23.0)
        >>> 2*pA
        (6,10)
        >>> pA*2
        (6,10)
        >>>
        ```
        """
        result = complex.__mul__(self, other)
        if result is NotImplemented:
            return NotImplemented
        return Point(result)

    __rmul__ = __mul__ # commutative

    def __truediv__(self, other)->"Point":
        """
        Division of complex number

        ```pycon
        >>> pA = Point(2, 3)
        >>> 1/pA # pytest: +ELLIPSIS
        (0.154...,-0.231...)
        >>> pA/2 # pytest: +ELLIPSIS
        (1,1.5)
        >>>
        ```
        """
        result = complex.__truediv__(self, other)
        if result is NotImplemented:
            return NotImplemented
        return Point(result)

    def __rtruediv__(self, other)-> "Point":
        result = complex.__rtruediv__(self, other)
        if result is NotImplemented:
            return NotImplemented
        return Point(result)

    def __neg__(self)-> "Point":
        return type(self)(super().__neg__())


    def __matmul__(self, other:float|complex)-> float:
        """ dot product: `a @ b`

        ```pycon
        >>> pA = Point(-3, 2)
        >>> pA @ (2 + 3j)
        0.0
        >>> pA @ 2
        -6.0
        >>> 2@pA
        -6.0
        >>>
        ```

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

        ```pycon
        >>> pA = Point(2, 3)
        >>> pB = Point(1, 4)
        >>> pA ^ pB
        5.0
        >>> pB ^ pA
        -5.0
        >>>
        ```

        """
        try:
            o = complex(other)
        except TypeError:
            return NotImplemented
        return self.real * o.imag - self.imag * o.real

    def __repr__(self):
        return f"({self.real:.{DIGITS}g},{self.imag:.{DIGITS}g})"


    def __eq__(self, other:object) -> bool:
        if self is other:
            return True
        if not isinstance(other, Point):
            return NotImplemented
        return is_zero( (self - other).modulus )

    def __hash__(self) -> int:
        return hash( (self.real, self.imag) )


class PointError(ValueError):
    def __init__(self, method, message, *args):
        super().__init__(message, *args)
        self.method = method

    def __str__(self):
        name = getattr(self.method, "__qualname__", str(self.method))
        return f"{name}: {super().__str__()}"

class PointPosition(Enum):
    r"""
    [tkz-elements:38.5.] Geometric objects provide a unified classification interface based on three possible states:

    Attributes
    ----------
    ON : PointPosition
        point on the object
    IN : PointPosition
        point inside the object (line: in segment)
    OUT : PointPosition
        point outside the object
    """
    ON = "ON"
    IN = "IN"
    OUT = "OUT"

def _rotate_point(center:Point, a:float, pt:Point)-> Point:
    r"""rotate a point pt around a point center about a in Radiant.
    """
    r = Point(math.cos(a), math.sin(a))
    return r * (pt - center) + center

def _translation(u:complex, p:complex) -> Point:
    r"""
    translate a point p along the vector u (represents as complex)
    """
    return Point(u + p)

def _homothety(c:Point, t:float, p:Point) -> Point:
    return c + t * (p - c)

def _symmetry(c:Point, pt:Point):
    return 2 * c - pt
   