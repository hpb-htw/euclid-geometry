from .point import Point


class ListPoint:
    """[tkz-elements:25]
    The list_point class represents an ordered list of points.
    It is primarily intended as a lightweight container used to store
    and manipulate multiple points produced by geometric constructions,
    intersections, or iterative algorithms.

    Unlike geometric objects such as lines or circles,
    a list_point object does not define intrinsic geometry.
    Its purpose is to facilitate grouping, iteration, and data transfer[...].
    """
    def __init__(self, *points:list[Point]):
        if len(points) == 1 and not isinstance(points[0], Point):
            points = points[0]
        self._points = list(points)

    def __getitem__(self, index):
        return self._points[index]

    def __len__(self):
        return len(self._points)
