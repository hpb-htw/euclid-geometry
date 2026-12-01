from .shape import PointLike, PointShape

def rotate90(o:PointLike, a:PointLike, ccw:bool=True) -> PointShape:
    r"""Rotate a point `a` around the point `o` about 90 degree, 
    ccw = True for positive direction, ccw = False for negative direction
    """
    ox, oy = o if isinstance(o,tuple) else (o.real, o.imag)
    ax, ay = a if isinstance(a,tuple) else (a.real, a.imag)
    dx = ax - ox; dy = ay - oy
    if ccw:
        return PointShape(ox - dy, oy + dx)
    return PointShape(ox + dy, oy -dx)


def _midpoint(a:PointShape|complex, b:PointShape|complex) -> complex:    
    return (a + b) / 2