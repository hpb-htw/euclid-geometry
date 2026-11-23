from numbers import Number
from collections.abc import Sequence
import numpy as np

from .aux import DIGITS, EPSILON


class Matrix:

    def __init__(self, object:Sequence[Sequence[Number]]):
        r"""

        Usage:

        ```pycon
        >>> Matrix([[1, 2],[3, 4]])
        [[1, 2], [3, 4]]
        >>> Matrix( [[-1.555555555, 3.456790],[-2.23456789012, 0.00001]] )
        [[-1.56, 3.46], [-2.23, 1e-05]]
        >>>
        ```

        Bad data:

        ```pycon
        >>> Matrix([[1.2, 3.4, -1.5], [3, 4], [2, 4, 6]]) # doctest: +IGNORE_EXCEPTION_DETAIL
        Traceback (most recent call last):
        ...
        MatrixError:
        >>>
        ```

        """
        data = []
        self._rows = len(object)
        self._cols = len(object[0])
        for idx,row in enumerate(object):
            if len(row) != self._cols:
                raise MatrixError(Matrix.__init__, f"The {idx}. Row does not have the same number of element as other.")
            data.append(row)
        self._data = np.array(data, dtype=np.complex128)
        if len(self._data.shape) != 2:
            raise MatrixError(Matrix.__init__, f"Data is not a matrix")
        pass

    def transpose(self)-> "Matrix":
        data = self._data.T.copy()
        return Matrix(data)  # ty: ignore[invalid-argument-type]
    pass

    def __repr__(self):
        def fn(z):
            if abs(z.imag) < EPSILON:
                return f"{z.real:.{DIGITS}g}"
            return f"{z.real:.{DIGITS}g}{z.imag:+.{DIGITS}g}j"
        def row_fn(row):
            return f"[{', '.join([fn(x) for x in row])}]"

        as_str_flat = [ row_fn(x) for x in self._data ]
        return f"[{', '.join(as_str_flat)}]"


class MatrixError(ValueError):
    def __init__(self, method, message, *args):
        super().__init__(message, *args)
        self.method = method

    def __str__(self):
        name = getattr(self.method, "__qualname__", str(self.method))
        return f"{name}: {super().__str__()}"