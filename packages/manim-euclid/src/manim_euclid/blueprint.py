import math

from manim import *

from .style import STYLE, merge

class Blueprint:
    r"""
    generates MObject in conjunction with a ComplexPlane.

    For most common usecases one can extend the ready-to-run class `BlueprintImg` as followings:

    ```pycon
    >>> # file: common-case.py
    >>> from manim_euclid import BlueprintImg, render_manim_scene, render_manim_image
    >>> p = 1 + 3j; o = -1 + 4j
    >>> # other construction ....
    >>> axis = Blueprint.make_axis([-1, 1], [0, 4])
    >>> class DrawPoint(BlueprintImg):
    ...     def construct(self) -> None:
    ...         # always call `setup_axis` at first to set up axis and the attribute
    ...         # `bp:Blueprint`
    ...         self.setup_axis(axis)
    ...         self.draw_point(p)
    ...         self.draw_point(o)
    ...         self.wait()
    >>> video = render_manim_scene(lambda : DrawPoint(), "BlueprintCommonCaseUsage")
    >>> video.exists()
    True
    >>> img = render_manim_image(lambda : DrawPoint(), "BlueprintCommonCaseUsageImage")
    >>> img.exists()
    True
    >>>
    ```

    Instead of using `render_manim_scene`, once can also call `manim` from CLI as usually:

    ```bash
    uv run manim common-case.py DrawPoint
    ```

    The result is shown below:

    [Video: BlueprintCommonCaseUsage](../zzz-media/videos/2160p30/BlueprintCommonCaseUsage.mp4)

    ![BlueprintCommonCaseUsageImage](../zzz-media/images/BlueprintCommonCaseUsageImage.png)

    Here is an example of low-level usage of `Blueprint` as general purpose bridge between constructions and
    Manim Scene.

    ![BlueprintGeneralUsage](../zzz-media/images/BlueprintGeneralPurpose.png)

    ```pycon
    >>> import manim as mn
    >>> from manim_euclid import Blueprint, Style, styling, render_manim_image, STYLE
    >>> class DrawPoints(mn.Scene):
    ...     def __init__(self):
    ...         super().__init__()
    ...         self.axis = Blueprint.make_axis([-1, 1], [0, 4])
    ...         self.bp = Blueprint(self.axis)
    ...
    ...     def setup_background(self):
    ...         self.camera.background_color = STYLE.scene.background_color
    ...
    ...     def initial_grid(self):
    ...         self.play(mn.Create(self.bp.grid), run_time=3)
    ...         self.play(mn.Create(self.bp.ticks), run_time=1)
    ...
    ...     def draw(self):
    ...         a = self.bp.draw_point( 1 + 3j)
    ...         b = self.bp.draw_point(-1 + 4j)
    ...         self.play( mn.Create(a), mn.Create(b) )
    ...
    ...     def construct(self) -> None:
    ...         # one can comment out one of these method call to save time
    ...         # during devlopment time
    ...         self.setup_background()
    ...         self.initial_grid()
    ...         self.draw()
    ...         self.wait()
    >>> img = render_manim_image(lambda : DrawPoints(), "BlueprintGeneralPurpose")
    >>> img.exists()
    True
    >>>
    ```

    """

    def __init__(self, axis:tuple[ComplexPlane, VGroup]):
        self.complex_plane = axis[0]
        self.grid = axis[1]
        self.ticks = VGroup(self.complex_plane.x_axis.ticks, self.complex_plane.y_axis.ticks)
        pass

    def draw_point(self, p:complex, **kwargs)-> Dot:
        r"""

        ![BlueprintDrawPoint](../zzz-media/images/BlueprintDrawPoint.png)

        ```pycon
        >>> from manim_euclid import Blueprint, BlueprintImg, render_manim_image
        >>> axis = Blueprint.make_axis([0,3], [0,3])
        >>> p = 2 + 2j; o = 0 + 0j
        >>> class DrawPoint(BlueprintImg):
        ...     def construct(self) -> None:
        ...         self.setup_axis(axis)
        ...         self.draw_point(p)
        ...         self.draw_point(o)
        >>> img = render_manim_image(lambda : DrawPoint(), "BlueprintDrawPoint")
        >>> img.exists()
        True
        >>>
        ```

        Parameters
        ----------
        p
        kwargs

        Returns
        -------

        """
        style = STYLE.dot
        dot_config = merge(style, kwargs).to_dict()
        dot = Dot(self.complex_plane.n2p(p), **dot_config)
        return dot

    def draw_points(self, *points:complex, **kwargs)-> list[Dot]:
        r"""
        Draws a list of Points on the complex plane

        ![BlueprintDrawPoints](../zzz-media/images/BlueprintDrawPoints.png)

        ```pycon
        >>> from manim_euclid import BlueprintImg, Blueprint, render_manim_image
        >>> axis = Blueprint.make_axis([0, 5], [0,5])
        >>> points = [ i + i*1j for i in range(6)]
        >>>
        >>> class DrawPoints(BlueprintImg):
        ...     def construct(self) -> None:
        ...         self.setup_axis(axis)
        ...         self.draw_points(*points)
        >>> img = render_manim_image(lambda : DrawPoints(), "BlueprintDrawPoints")
        >>> img.exists()
        True
        >>>
        ```

        Parameters
        ----------
        points
        kwargs

        Returns
        -------

        """
        dots = [self.draw_point(d, **kwargs) for d in points]
        return dots


    @staticmethod
    def make_axis(x_range, y_range, extend=0.5, extend_x=None, extend_y=None,
                  length_scale=1) -> tuple[ComplexPlane, VGroup]:
        """Usage:



        Parameters
        ----------
        x_range:
            Range of x-Axis, [minimum, maximum]
        y_range:
            Range of y-Axis, [minimum, maximum]
        extend:
            extend in both x and y direction
        extend_x:
            extend in x direction
        extend_y:
            extend in y drection
        length_scale:
            scale length of x and y


        Returns
        -------
        ComplexPlane
        """
        x_length = x_range[1] - x_range[0]
        y_length = y_range[1] - y_range[0]
        _x_range = [*x_range]
        _y_range = [*y_range]
        complex_plane = ComplexPlane(
            x_range=[*x_range, 1], x_length=x_length * length_scale,
            y_range=[*y_range, 1], y_length=y_length * length_scale,
            x_axis_config=STYLE.axis,
            y_axis_config=STYLE.axis,
            background_line_style={"stroke_opacity": 0},
            faded_line_style={"stroke_opacity": 0},
            tips=False
        )
        xs = [x for x in integer_range(x_range[0], x_range[1])][1:]
        ys = [y * 1j for y in integer_range(y_range[0], y_range[1])][1:]
        complex_plane.add_coordinates(*xs, *ys)
        grid = integer_grid(complex_plane, extend, extend_x, extend_y)
        return (complex_plane, grid)

    pass


def integer_range(a, b, include_start=True, include_end=True):
    lo, hi = math.ceil(a), math.floor(b)
    if not include_start and lo == a:
        lo += 1
    if not include_end and hi == b:
        hi -= 1
    return range(lo, hi + 1)


def integer_grid(plane, extend=.5, extend_x=None, extend_y=None,
                 include_start=True, include_end=True, **line_style):
    """Grid lines at the integers inside the plane's ranges.

    extend:   how far the lines stick out beyond the range (plane units)
    extend_x: extension of the horizontal lines (defaults to extend)
    extend_y: extension of the vertical lines (defaults to extend)
    """
    extend_x = extend if extend_x is None else extend_x
    extend_y = extend if extend_y is None else extend_y

    x0, x1 = plane.x_range[0], plane.x_range[1]
    y0, y1 = plane.y_range[0], plane.y_range[1]

    style = STYLE.grid
    grid_style = merge(style, line_style).to_dict()

    grid = VGroup()
    # vertical lines
    for x in integer_range(x0, x1, include_start, include_end):
        grid.add(Line(plane.c2p(x, y0 - extend_y),
                      plane.c2p(x, y1 + extend_y), **grid_style))
    # horizontal lines
    for y in integer_range(y0, y1, include_start, include_end):
        grid.add(Line(plane.c2p(x0 - extend_x, y),
                      plane.c2p(x1 + extend_x, y), **grid_style))
    return grid
