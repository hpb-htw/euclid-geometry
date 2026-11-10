import math
from enum import Enum
from typing import Final

DIGITS: Final = 3
"""Default number of decimal digits used by display a number.
Example:

```pycon
>>> import euclid_geometry as e
>>> x = 12
>>> print(f"{x:{e.DIGITS}g}")
12
```
"""

EPSILON: Final[float] = 1E-12 #sys.float_info.epsilon
"""Absolute numeric tolerance: `1E-12`. Don't use `sys.float_info.epsilon`. This is very strict!"""

TAU: Final[float] = 2*math.pi
r"""Constant for `2*math.pi`"""


class PointRelation(Enum):
    r"""
    [tkz-elements:38.5.] Geometric objects provide a unified classification interface based on three possible states:

    Attributes
    ----------
    ON : PointRelation
        point on the object
    IN : PointRelation
        point inside the object (line: in segment)
    OUT : PointRelation
        point outside the object
    BEFORE :
    AFTER :
    BETWEEN :
    """
    ON = "ON"
    IN = "IN"
    OUT = "OUT"
    BEFORE = "BEFORE"
    AFTER = "AFTER"
    BETWEEN = "BETWEEN"

class LineCircleRelation(Enum):
    DISJOIN = "DISJOIN"
    TANGENT = "TANGENT"
    SECANT = "SECANT"


class LineLineRelation(Enum):
    IDENTICAL = "IDENTICAL"
    PARALLEL = "PARALLEL"
    INTERSECT = "INTERSECT"


def format_complex(z, digits=DIGITS, tol=EPSILON):
    r"""
    Formats a complex number to a comon annotation

    ```pycon
    >>> import numpy as np
    >>> format_complex(1 + 2j)
    '1+2i'
    >>> format_complex(complex(1, -1))
    '1-i'
    >>> format_complex(np.complex128(2 + 1j))
    '2+i'
    >>> format_complex(3.14159)
    '3.14'
    >>> format_complex(np.float64(2.5))
    '2.5'
    >>> format_complex(1e-140 + 0j)
    '0'
    >>>
    ```

    Parameters
    ----------
    z
    digits
    tol

    Returns
    -------

    """
    real = z.real
    imag = z.imag

    real_str = f"{real:.{digits}g}" if abs(real) >= tol else ""

    if abs(imag) < tol:
        return real_str or "0"

    if abs(abs(imag) - 1) < tol:
        imag_str = "i"
    else:
        imag_str = f"{abs(imag):.{digits}g}i"

    if imag > 0:
        return f"{real_str}+{imag_str}" if real_str else imag_str
    else:
        return f"{real_str}-{imag_str}" if real_str else f"-{imag_str}"