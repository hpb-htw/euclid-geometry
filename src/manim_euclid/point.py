import cmath
import math
from numbers import Number


class Point(complex):
    """Complex number that also acts as a 2D-point."""
    __slots__ = ()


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


    @classmethod
    def polar(cls, r: float, an:float)-> "Point":
        """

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
        """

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