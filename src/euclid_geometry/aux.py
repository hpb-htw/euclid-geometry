import sys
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

EPSILON: Final[float] = sys.float_info.epsilon
"""Absolute numeric tolerance"""



