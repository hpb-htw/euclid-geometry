import math
from numbers import Number

from .point import Point
from .aux import TAU, EPSILON


# -----------------------------
# ------------- angle ---------
def get_angle(a:Point, b:Point, c:Point) -> float:
    r"""
    calculates the oriented angle bac at Point a in (-pi, pi]
    """
    if (b - a).modulus < EPSILON or (c- a).modulus < EPSILON:
        raise ValueError("the angle is undefined (two points are identical)")
    # vectors AB = b - a, AC = c - a
	# (AC / AB).argument = angle that turns AB onto AC
    return ((c - a)/(b - a)).argument

def inner_angle(a:Point, b:Point, c:Point) -> float:
    r"""
        Inner angle
    """
    return abs(get_angle(a, b, c))


def angle_normalize(a:float)-> float:
    """
    return an angle in [0,2pi)

    Usage:

    ```pycon
    >>> import math
    >>> angle = 4.5 * math.pi # that is 810 degree
    >>> math.degrees( angle_normalize(angle) ) # counter-clockwise
    90.0
    >>> math.degrees( angle_normalize(-angle) ) # that is -90
    270.0
    >>> math.degrees( angle_normalize(-math.pi/2) ) # that is -90
    270.0
    >>>
    ```
    """
    return a % TAU

def get_angle_normalize(a:Point, b:Point, c:Point) -> float:
    r"""
    normalized the angle bac at point a in [0, 2*pi)
    """
    return angle_normalize(get_angle(a, b, c))



# -----------------------------
# ---------ENDE angle ---------

def oriented_area2_(x1:float, y1:float,
                    x2:float, y2:float,
                    x3:float, y3:float)-> float:
    r"""
    Computes the 2D cross product (signed area) of the triangle
  formed by (x1,y1), (x2,y2), and (x3,y3).

  Returns:
    > 0 if counter-clockwise (left turn),
    < 0 if clockwise (right turn),
    = 0 if colinear.

  Equivalent to the imaginary part of the complex wedge product:
    (z2 - z1) ^ (z3 - z1)
  where zi = xi + i*yi
    Parameters
    ----------
    x1
    y1
    x2
    y2
    x3
    y3

    Returns
    -------
    float
        oriented area inside three points
    """
    return (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)

def det3pt_(z1:Point, z2:Point, z3:Point)-> float:
    """
    # det3pt_ (orient2d): determinant of three points
    """
    return oriented_area2_(z1.real, z1.imag, z2.real, z2.imag, z3.real, z3.imag)

def is_linear_(z1:Point, z2:Point, z3:Point)->bool:
    return abs(det3pt_(z1, z2, z3)) < EPSILON


def barycenter(*pw:tuple[complex,float])->complex:
    summ = 0; weight = 0
    for c,w in pw:
        summ += c * w
        weight += w
    if abs(weight) < EPSILON:
        raise ValueError("the sum of the weights is zero")
    return summ / weight

def length(a:complex, b:complex)-> float:
    return abs(a - b)