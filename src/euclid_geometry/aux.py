from typing import Final

DIGITS: Final = 3
"""Default number of decimal digits used by display a number.
Example:

```python
>>> import euclid_geometry as e
>>> x = 12
>>> print(f"{x:{e.DIGITS}g}")
12
```
"""

EPSILON: Final[float] = 10e-9
"""Absolute numeric tolerance"""
