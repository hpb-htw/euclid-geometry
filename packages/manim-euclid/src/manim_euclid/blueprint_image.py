# This file is deprecated and will be removed
#
import logging
import math

import numpy as np

from pathlib import Path
from typing import Callable

from manim import *

from .style import STYLE, merge


class BlueprintImage:
    """encapsulate draw commands in a Manim Scene to make images"""

    def __init__(self, grid:tuple[ComplexPlane, VGroup],
                 add_grid=True, add_coordinates=True):
        """Create a Blueprint in a Scene

        ![Blueprint Constructor](../zzz-media/images/BlueprintImgageConstructor.png )

        Usage:
        ```python
        >>> from manim_euclid import BlueprintImage
        >>> import manim as mn
        >>> def draw():
        ...     x_range = [1, 4]; y_range = [3, 5]
        ...     axis = BlueprintImage.make_axis(x_range, y_range)
        ...     bp = BlueprintImage(axis, add_grid=True)
        ...     dA = bp.draw_point( 2+3j )
        ...     dB = bp.draw_point( 4+5j )
        ...     # debug
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "BlueprintImgageConstructor")
        >>> img.is_file()
        True
        >>>
        ```

        Parameters
        ----------
        grid
        """
        self.scene = Scene()
        self.scene.camera.background_color = STYLE.scene.background_color
        self.complex_plane = grid[0]
        self.grid = grid[1]
        if add_grid:
            self.scene.add(self.grid)
        if add_coordinates:
            self.scene.add(self.complex_plane)
            ticks = VGroup(self.complex_plane.x_axis.ticks, self.complex_plane.y_axis.ticks)
            self.scene.add(ticks)
        pass

    def draw_point(self, p:complex, **kwargs)-> Dot:
        """
        Draws a point on complex plane.

        Parameters
        ----------
        p:
            coordinates of the point as a complex number.
        kwargs:
            (optical) option of the drawn point, which is used to draw Manim Dot

        Returns
        -------
        Dot:
            Manim Dot
        """
        style = STYLE.dot
        dot_config = merge(style, kwargs).to_dict()
        dot = Dot(self.complex_plane.n2p(p), **dot_config)
        self.scene.add(dot)
        return dot

    def draw_points(self, *points:complex, **kwargs ):
        """
        Draw a list of points:

        ![Blueprint Draw Points](../zzz-media/images/BlueprintImageDrawPoints.png )

        ```pycon
        >>> import cmath
        >>> def draw():
        ...     x_range = [0, 3]; y_range = [0, 3]
        ...     axis = BlueprintImage.make_axis(x_range, y_range)
        ...     bp = BlueprintImage(axis, add_grid=True)
        ...     l = 3
        ...     a = 0 + 0j; b = cmath.rect(l, cmath.pi/3); c = l + 0j
        ...     p = bp.draw_points(a, b, c)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "BlueprintImageDrawPoints")
        >>> img.is_file()
        True
        >>>
        ```

        Parameters
        ----------
        points
        **kwargs

        Returns
        -------
        list[Dot]
            dots which represent the plotted points
        """
        dots = [self.draw_point(d, **kwargs) for d in points]
        return dots

    def add_label(self, dot:Dot, label:Text|MathTex, radius=0.5, direction_deg=45):
        """add a label next to a dot.


        Parameters
        ----------
        dot
            a Manim Dot
        label
            a Manim Label
        radius
            distance from center of the dot to the label.
            A Unit-Length is according to Manim as same as the Unit-Length of Complex Plane.
        direction_deg
            direction vector for the angle (0° = +x, 90° = +y, counterclockwise)

        Returns
        -------
        the label
        """
        offset = radius * np.array([np.cos(np.deg2rad(direction_deg)),
                                np.sin(np.deg2rad(direction_deg)),
                                0])
        label.move_to(dot.get_center() + offset)
        self.scene.add(label)
        return label

    def add_tex_label(self, dot:Dot, tex:str, radius=0.5, direction_deg=45, **kwargs)-> MathTex:
        r"""

        ![Blueprint.add_tex_label](../zzz-media/images/BlueprintImageAddTexLabel.png)

        Usage:
        ```pycon
        >>> from manim_euclid import BlueprintImage
        >>> import manim as mn
        >>> def draw():
        ...     x_range = [0, 3]; y_range = [0, 3.5]
        ...     axis = BlueprintImage.make_axis(x_range, y_range)
        ...     bp = BlueprintImage(axis, add_grid=True)
        ...     dA = bp.draw_point( 2+3j )
        ...     label = bp.add_tex_label(dA, r"\alpha", **{"fill_color": mn.RED})
        ...     ilabel = bp.add_tex_label(dA, f"2 + 3i", radius=0.5, direction_deg=180)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "BlueprintImageAddTexLabel")
        >>> img.is_file()
        True
        >>>
        ```

        Parameters
        ----------
        dot
        tex
        radius
        direction_deg
        kwargs

        Returns
        -------
        MathTeX
        """
        style = STYLE.label
        label_config = merge(style, kwargs).to_dict()
        label = MathTex(tex, **label_config)
        return self.add_label(dot, label, radius, direction_deg)

    def add_text_label(self, dot:Dot, text:str, radius=0.5, direction_deg=45, **kwargs)-> Text:
        r"""
        Add mixed label next to a Manim Dot

        ![BlueprintAddTextLabel](../zzz-media/images/BlueprintImageAddTextLabel.png)

        Usage:

        ```pycon
        >>> from manim_euclid import BlueprintImage
        >>> import manim as mn
        >>> def draw():
        ...     x_range = [0, 3]; y_range = [0, 3.5]
        ...     axis = BlueprintImage.make_axis(x_range, y_range)
        ...     bp = BlueprintImage(axis, add_grid=True)
        ...     dA = bp.draw_point( 2+3j )
        ...     label = bp.add_text_label(dA, r"Pkt mit Beschriftung: $\alpha$",
        ...         radius=0.5, direction_deg=90,
        ...         **{"fill_color": mn.RED})
        ...     ilabel = bp.add_text_label(dA, r"Koordinaten: $2 + 3i$",
        ...         radius=0.5, direction_deg=270)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "BlueprintImageAddTextLabel")
        >>> img.is_file()
        True
        >>>
        ```

        Parameters
        ----------
        dot
        text
        radius
        direction_deg
        kwargs

        Returns
        -------
        Tex
            Manim Tex Object
        """
        style = STYLE.label
        label_config = merge(style, kwargs).to_dict()
        label = Tex(text, **label_config)
        return self.add_label(dot, label, radius, direction_deg)

    def draw_labeled_points(self, *points_with_label:tuple[complex,str],
                            radius=0.5, direction_deg=45, **kwargs) -> list[tuple[Dot,MathTex]]:
        labeled_dots = []
        for p,l in points_with_label:
            dot = self.draw_point(p, **kwargs)
            tex = self.add_tex_label(dot, l, radius, direction_deg, **kwargs)
            labeled_dots.append( (dot,tex) )
        return labeled_dots


    def draw_polygon(self, *points:complex, **kwargs):
        """

        ![Blueprint Draw Points](../zzz-media/images/BlueprintImageDrawPolygon.png )

        Usage:

        ```pycon
        >>> import cmath
        >>> def draw():
        ...     x_range = [0, 3]; y_range = [0, 3]
        ...     axis = BlueprintImage.make_axis(x_range, y_range)
        ...     bp = BlueprintImage(axis, add_grid=True)
        ...     l = 3
        ...     a = 0 + 0j; b = cmath.rect(l, cmath.pi/3); c = l + 0j
        ...     p = bp.draw_polygon(a, b, c)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "BlueprintImageDrawPolygon")
        >>> img.is_file()
        True
        >>>
        ```

        Parameters
        ----------
        points
            polygon corners

        kwargs
            optical setting, forward to parent

        Returns
        -------
        Polygon
            Manim Polygon
        """
        dots = [ self.complex_plane.n2p(p) for p in points]
        polygon = Polygon(*dots, **kwargs)
        self.scene.add(polygon)
        return polygon

    def draw_line(self, pA:complex, pB:complex, k:float=0.2, ka:float=None, kb:float=None, **kwargs)-> Line:
        """
        Draws a line through pA and pB with extend to both end of k times the length of segment (pA,pB).

        Parameters
        ----------
        pA:
            First Point
        pB:
            Second Point
        k:
            extend factor
        ka
        kb
        kwargs:
            forward to Constructor of Line

        Returns
        -------
        Line:
            Manim Line include the extended length
        """
        if ka is None: ka = k;
        if kb is None: kb = k;
        ab = pB - pA
        pC = pB + kb*ab # extend B to k*ab
        pD = pA - ka*ab # extend A to k*ab
        dC = self.complex_plane.n2p(pC)
        dD = self.complex_plane.n2p(pD)
        style = STYLE.line
        line_style = merge(style, kwargs).to_dict()
        line = Line(dC, dD, **line_style)
        self.scene.add(line)
        return line

    def draw_segment(self, pA:complex, pB:complex, **kwargs)-> Line:
        """
        Draws a segment from pA to pB.

        Parameters
        ----------
        pA:
            First Point
        pB:
            Second Point
        kwargs:
            Forwards to Line constructor

        Returns
        -------
        Line:
            Manim Line
        """
        dC = self.complex_plane.n2p(pA)
        dD = self.complex_plane.n2p(pB)
        style = STYLE.line
        line_style = merge(style, kwargs).to_dict()
        line = Line(dC, dD, **line_style)
        self.scene.add(line)
        return line


    def add_tex_label_to_line(self, line:Line, label:str,
                              at=0.5, **label_kwargs):
        label_position = Dot(line.get_start() + (line.get_end() - line.get_start()) * at)
        return self.add_tex_label(label_position, label, **label_kwargs)


    def draw_labeled_segment(self, pA:complex, pB:complex,
                               label:str, at=0.5, **label_kwargs):
        r"""
        ![BlueprintImage Draw labeld segment](../zzz-media/images/BlueprinImagetDrawLabeledSegment.png)

        Usage:

        ```pycon
        >>> from manim_euclid import BlueprintImage,render_manim_image
        >>> def draw():
        ...     pA = 1 + 2j; pB = -3 + 2.5j
        ...     axis = BlueprintImage.make_axis([-3,1], [0,3])
        ...     bp = BlueprintImage(axis)
        ...     bp.draw_labeled_segment(pA, pB, r"\vec{v}",
        ...         at=0.25, direction_deg=90, radius=0.25)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "BlueprinImagetDrawLabeledSegment")
        >>> img.exists()
        True
        >>>
        ```

        Parameters
        ----------
        pA
        pB
        label
        at
        label_kwargs

        Returns
        -------
        Line
            Manim Line represents the drawn vector
        """
        ab = self.draw_segment(pA,pB)
        self.add_tex_label_to_line(ab, label,at=at,**label_kwargs)
        return ab

    def draw_vector(self, pA:complex, pB:complex, **vector_kwargs):
        r"""

        ![BlueprintDrawvector](../zzz-media/images/BlueprintImageDrawVector.png)

        ```pycon
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> import manim as mn
        >>> a = 1 + 3j; b = -1 + 4j
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([-1,1], [3, 4])
        ...     bp = BlueprintImage(axis)
        ...     bp.draw_vector(a, b, stroke_color=mn.RED_E)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "BlueprintImageDrawVector")
        >>> img.exists()
        True
        >>>
        ```

        Parameters
        ----------
        pA
        pB
        vector_kwargs

        Returns
        -------
        Line
            Manim Line, which represents the vector
        """
        vector_style = STYLE.vector
        vector_style = merge(vector_style, vector_kwargs).to_dict()
        tip = vector_style["tip"]
        tip.set_color( vector_style["stroke_color"] )
        del vector_style["tip"]; del vector_style['tip_length']; del vector_style['tip_width']
        ab = self.draw_segment(pA, pB, **vector_style)
        ab.add_tip(tip=tip)
        return ab


    def draw_labeled_vector(self, pA:complex, pB:complex,
                            label:str, at=0.5, **label_kwargs):
        r"""

        ![Draw labeled vector](../zzz-media/images/BlueprintImageDrawLabeledVector.png)

        ```pycon
        >>> from manim_euclid import BlueprintImage,render_manim_image
        >>> def draw():
        ...     pA = 1 + 2j; pB = -3 + 2.5j
        ...     axis = BlueprintImage.make_axis([-3,1], [0,3])
        ...     bp = BlueprintImage(axis)
        ...     bp.draw_labeled_vector(pA, pB, r"\vec{v}",
        ...         at=0.70, direction_deg=90, radius=0.25)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "BlueprintImageDrawLabeledVector")
        >>> img.exists()
        True
        >>>
        ```

        Parameters
        ----------
        pA:
            first point (tail) of vector
        pB:
            second point (head) of vector
        label:
            label of vector
        at:
            postion of label: 0= at tail, 1 = at head
        **label_kwargs
            (optical) Option, forwards to constructor of label

        Returns
        -------
        Line
            Manim Line
        """
        ab = self.draw_segment(pA,pB)
        ab.add_tip( ArrowTriangleFilledTip() )
        self.add_tex_label_to_line(ab, label, at=at, **label_kwargs)
        return ab


    def draw_segments(self, *segments:tuple[complex,complex], **kwargs)-> list[Line]:
        """

        Parameters
        ----------
        segments:
            Segments to be drawn

        kwargs:
            forward to line Constructor

        Returns
        -------
        [Line]:
            list of Manim Line
        """
        return [ self.draw_segment(s[0], s[1], **kwargs) for s in segments ]

    def draw_circle(self, center:complex, through:complex, **circle_kwarg)-> Circle:
        r"""

        ![BlueprintDrawCircle](../zzz-media/images/BlueprintImageDrawCircle.png)

        ```python
        >>> def construct() -> Scene:
        ...     axis = BlueprintImage.make_axis([0,5], [0,5])
        ...     bp = BlueprintImage(axis, add_grid=True)
        ...     center = 2.5+2.5j
        ...     bp.draw_circle( center, 0+0j )
        ...     bp.draw_point(center)
        ...     return bp.get_scene()
        >>> img = render_manim_image(construct, "BlueprintImageDrawCircle")
        >>> img.is_file()
        True
        >>>
        ```

        Parameters
        ----------
        center
        through
        circle_kwarg

        Returns
        -------

        """
        c = self.complex_plane.n2p(center)
        t = self.complex_plane.n2p(through)
        r = np.linalg.norm(c - t)
        style = STYLE.circle
        circle_style = merge(style, circle_kwarg).to_dict()
        circle = Circle(radius=r, arc_center=c, **circle_style)
        self.scene.add(circle)
        return circle

    def get_scene(self):
        """

        Returns
        -------
        Scene:
            the ready-to-render scene
        """
        return self.scene


    @staticmethod
    def make_axis(x_range, y_range, extend=0.5, extend_x=None, extend_y = None,
                  length_scale=1) -> tuple[ComplexPlane,VGroup]:
        """Usage:

        ```python
        >>> def construct() -> Scene:
        ...     axis = BlueprintImage.make_axis([2,4], [3,5])
        ...     bp = BlueprintImage(axis, add_grid=True)
        ...     return bp.get_scene()
        >>> img = render_manim_image(construct, "BlueprintImageImageMakeAxis")
        >>> img.is_file()
        True
        >>>
        ```
        ![make_axis](../zzz-media/images/MakeAxis.png)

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

    def integers(a, b):
        lo, hi = math.ceil(a), math.floor(b)
        if not include_start and lo == a:
            lo += 1
        if not include_end and hi == b:
            hi -= 1
        return range(lo, hi + 1)

    style = STYLE.grid
    grid_style = merge(style, line_style).to_dict()

    grid = VGroup()
    for x in integers(x0, x1):                      # vertical lines
        grid.add(Line(plane.c2p(x, y0 - extend_y),
                      plane.c2p(x, y1 + extend_y), **grid_style))
    for y in integers(y0, y1):                      # horizontal lines
        grid.add(Line(plane.c2p(x0 - extend_x, y),
                      plane.c2p(x1 + extend_x, y), **grid_style))
    return grid



def render_manim_image(scene_fn:Callable, output_file:str, log_level=logging.WARNING)-> Path:
    r"""Rendern a Manim-Scene to image.
    This function can only apply Manim configuration in the scene,
    which is newly created in `scence_fn`.

    ```python
    >>> from manim_euclid import render_manim_image, STYLE, Style, styling
    >>> from manim import *
    >>> class SquareToCircle(Scene):
    ...     def construct(self):
    ...         self.camera.background_color = STYLE.scene.background_color
    ...         circle = Circle().scale(0.5)
    ...         circle.set_fill(PINK, opacity=0.5)
    ...
    ...         square = Square().scale(0.5)
    ...         square.rotate(PI / 4)
    ...
    ...         self.play(Create(square))
    ...         self.play(Transform(square, circle))
    >>> customized_style = Style()
    >>> customized_style.scene.background_color = "#7bffff"
    >>> with styling(customized_style):
    ...     img = render_manim_image(lambda : SquareToCircle(), "BlueprintImageSquareToCircle")
    >>> img.is_file()
    True
    >>>
    ```

    Parameters
    ----------
    scene_fn:
        a function, which return a Manim Scene

    output_file:
        path to the result image

    log_level:
        Log level for Manim

    Returns
    -------
    Path:
        Path to generated image
    """
    manim_config = {
        "pixel_width": 3840,
        "pixel_height": 2160,
        "frame_rate": 30,
        "save_last_frame": True,
        "format": "png",
        "use_opengl_renderer": False,
        "progress_bar": "none",  # or "none" to disable progress bar
        "output_file": output_file
    }
    manim_logger = logging.getLogger("manim")
    manim_log_level = manim_logger.getEffectiveLevel()
    try:
        manim_logger.setLevel(log_level)
        with tempconfig(manim_config):
            scene = scene_fn()
            scene.render()
        return scene.renderer.file_writer.image_file_path
    finally:
        manim_logger.setLevel(manim_log_level)




