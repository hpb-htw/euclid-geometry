import math
from numbers import Number

from .aux import TAU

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