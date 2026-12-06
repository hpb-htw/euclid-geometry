import math

from .mathtools import angle_normalize
from .aux import EPSILON, is_zero
from .point import Point


from .shape import (
    LineShape, LineLike, 
    CircleShape, CircleLike
)

from .line_fn import (LineShape, _distance_l_p, _projection_p_on_l, _intersection_ll)
from .circle_fn import (
    LineCircleRelation,
    _intersection_lc, _intersection_cc
)

# Line <-> Line
def intersection_ll(l1:LineLike, l2:LineLike, eps:float=EPSILON) -> Point|None:
    """calculates intersection points of two lines.

    Parameters
    ----------
    l1 : LineLike
        
    l2 : LineLike
        
    eps : float, optional
        

    Returns
    -------
    Point|None
        _description_
    """
    return _intersection_ll(l1, l2, eps)
        
# Line <-> Circle
def position_lc(line:LineLike, circle:CircleLike, eps:float=EPSILON) -> LineCircleRelation:
    r"""
    """
    pc,pt = circle
    r = abs(pc - pt)
    d = _distance_l_p(line, pc)    
    if d > r + eps:
        return LineCircleRelation.DISJOIN
    if is_zero(d - r, eps):
        return LineCircleRelation.TANGENT
    return LineCircleRelation.SECANT

def intersection_lc(line:LineLike, circle:CircleLike, eps:float=EPSILON) -> list[Point]:
    """calculates the intersection-points of a line and a circle

    Parameters
    ----------
    line : LineLike
        _description_
    circle : CircleLike
        _description_
    eps : float, optional
        _description_, by default EPSILON

    Returns
    -------
    list[Point]
        _description_
    """
    return _intersection_lc(line, circle, eps)


# Circle <-> Circle

def intersection_cc(c1:CircleLike, c2:CircleLike, eps:float=EPSILON) -> list[Point]:
    r"""_summary_

    Parameters
    ----------
    c1 : CircleLike
        _description_
    c2 : CircleLike
        _description_
    eps : float, optional
        _description_, by default EPSILON

    Returns
    -------
    list[Point]
        _description_
    """
    return _intersection_cc(c1, c2, eps)
