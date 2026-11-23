from .aux import EPSILON
from .shape import CircleShape

from .line_fn import (LineShape, distance_ppp)

from .circle_fn import LineCircleRelation


        
def position_lc(line:Line, circle:Circle, eps:float=EPSILON) -> LineCircleRelation:
    r"""
    """        
    r = circle.radius
    d = line.distance(circle.pC)
    if d > r + eps:
        return LineCircleRelation.DISJOIN
    if is_zero(d - r, eps):
        return LineCircleRelation.TANGENT
    return LineCircleRelation.SECANT