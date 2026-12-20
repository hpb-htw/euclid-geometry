import math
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


INV_PHI: Final[float] = (math.sqrt(5) - 1) / 2
r"the inverted gold ration"


def format_complex(z, digits=DIGITS, tol=EPSILON):
    r"""
    Formats a complex number to a common annotation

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



def signum(x):
    return (x > 0) - (x < 0)


def is_zero(f:float, eps:float=EPSILON)-> bool:
    return abs(f) < eps


def approx(x:float, y:float, eps:float=EPSILON) -> bool:
    return abs(x - y) < eps


class ShapeError(ValueError):
    "represents error caused by an invalid geometrical constellation"
    def __init__(self, method, message, *args):
        super().__init__(message, *args)
        self.method = method

    def __str__(self):
        name = getattr(self.method, "__qualname__", str(self.method))
        return f"{name}: {super().__str__()}"


