from typing import Callable, Any
from collections.abc import  Sequence

from .aux import DIGITS
from .point import Point,PointSequence


class ListPoint(Sequence,PointSequence):
    """[tkz-elements:25]
    The list_point class represents an ordered list of points.
    It is primarily intended as a lightweight container used to store
    and manipulate multiple points produced by geometric constructions,
    intersections, or iterative algorithms.

    Unlike geometric objects such as lines or circles,
    a list_point object does not define intrinsic geometry.
    Its purpose is to facilitate grouping, iteration, and data transfer[...].
    """
    def __init__(self, *points:Point|list[Point]):
        """Three variants (syntactical aspect)

        ```pycon
        >>> ps1 = ListPoint([
        ... Point(1, 2), Point(-2, 1), Point(0, 1.5)
        ... ])
        >>> ps2 = ListPoint(
        ... Point(1, 2), Point(-2, 1), Point(0, 1.5)
        ... )
        >>> ps3 = ListPoint(*[
        ... Point(1, 2), Point(-2, 1), Point(0, 1.5)
        ... ])
        >>> print(ps1)
        [(1,2), (-2,1), (0,1.5)]
        >>> str(ps1) == str(ps2) == str(ps3)
        True
        >>>
        ```

        To get the number of points in a ListPoint:

        ```pycon
        >>> points = ListPoint(
        ...     Point(1, 3), Point(6, 9), Point(-7.3, 4.2)
        ... )
        >>> len(points)
        3
        >>>
        ```

        To get a single point at Index i, i = 0 ... len-1:

        ```pycon
        >>> points = ListPoint(
        ...     Point(1, 3), Point(6, 9), Point(-7.3, 4.2)
        ... )
        >>> x,y = points[0].get()
        >>> x # +NUMERIC
        1.0
        >>> y
        3.0
        >>>
        ```

        Parameters
        ----------
        points
        """
        super().__init__()
        if len(points) == 1 and not isinstance(points[0], Point):
            points = points[0]
        self._points:list[Point] = list(points)

    def __getitem__(self, index):
        return self._points[index]

    def __len__(self):
        return len(self._points)

    """ # TODO
    def __iter__(self):
        # ...
        
    """

    def append(self, p:Point):
        """Append a new point to the ListPoint and returns itself"""
        if not isinstance(p, Point):
            raise ValueError("A Point is expected")
        self._points.append(p)
        return self

    def extend(self, *points:Point):
        for idx,point in enumerate(points):
            if not isinstance(point, Point):
                raise ValueError(f"A Point at {idx}.th place is expected")
            self._points.append(point)
        return self

    def barycenter(self)-> float|None:
        """

        ```pycon
        >>> points = ListPoint(
        ...     Point(1, 3), Point(6, 9), Point(-7.3, 4.2)
        ... )
        >>> center = points.barycenter()
        >>> type(center).__name__
        'Point'
        >>> center
        (-0.1,5.4)
        >>> empty_list = ListPoint()
        >>> print(empty_list.barycenter())
        None
        >>>
        ```

        Returns
        -------
        barray center: float
            the bary center of the points in the list with equal weight (1)
        none: None
            if the list is empty
        """
        if (n := len(self._points)) == 0:
            return None
        add = sum(self._points)
        return add/n


    # common functions like JS array
    def apply(self, fn:Callable[[int,Point],Any]) -> list:
        """Apply a function on all points in this list and returns
        a list of result of each call of fn.

        This method replaces the method foreach and map of the origin
        implementation of .foreach and .map in tkz-elements.

        ```pycon
        >>> points = ListPoint(
        ...     Point(4, 3), Point(3, 4), Point(-3, 4), Point(3, -4)
        ... )
        >>> distance = points.apply( lambda idx,p : f"{p.modulus:.{DIGITS}g}" )
        >>> " ".join(distance)
        '5 5 5 5'
        >>>
        ```

        """
        return [fn(idx,p) for idx,p in enumerate(self._points) ]

    def bbox(self):
        """
        return the bounding box of the points as a quatro (x_min, y_min, x_max, y_max)

        ```pycon
        >>> from euclid_geometry import Point, ListPoint
        >>> points = ListPoint(
        ...     Point(1, 3), Point(-1, 2.5), Point(3.5, -4.6)
        ... )
        >>> x_min, y_min, x_max, y_max = points.bbox()
        >>> print( " ".join([f"{c:.{DIGITS}g}" for c in [
        ...        x_min, y_min, x_max, y_max]]) )
        -1 3.5 -4.6 3.5
        >>>
        ```

        Returns
        -------
        (x_min, y_min, x_max, y_max)

        """
        x,y = zip(*[(p.re,p.im) for p in self._points])
        return min(x), max(x), min(y), max(x)


    def __repr__(self):
        return "[" + ", ".join( [f"({p.re:.{DIGITS}g},{p.imag:.{DIGITS}g})"
                           for p in self._points] ) + "]"

