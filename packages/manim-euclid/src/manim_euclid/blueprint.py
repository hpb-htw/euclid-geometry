import logging
import numpy as np

from pathlib import Path
from typing import Callable

from manim import *

from .style import STYLE, merge


class Blueprint:
    """helper class to generate MObject in conjunction with a NumberPlane"""

    def __init__(self, grid:ComplexPlane, add_grid=False):
        """Create a Blueprint in a Scene

        Usage:
        ```python
        >>> from manim_euclid import Blueprint
        >>> import manim as mn
        >>> def draw():
        ...     x_range = [1, 4]; y_range = [3, 5]
        ...     grid = Blueprint.make_axis(x_range, y_range, add_coordinates=True)
        ...     bp = Blueprint(grid, add_grid=True)
        ...     dA = bp.draw_point( 2+3j )
        ...     dB = bp.draw_point( 4+5j )
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "BlueprintConstructor")
        >>> img.is_file()
        True
        >>>
        ```

        ![Blueprint Constructor](../zzz-media/images/BlueprintConstructor.png )

        Parameters
        ----------
        scene
        grid
        """
        self.scene = Scene()
        self.scene.camera.background_color = STYLE.scene.background_color
        self.grid = grid
        if add_grid:
            self.scene.add(grid)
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
        dot = Dot(self.grid.n2p(p), **dot_config)
        self.scene.add(dot)
        return dot

    def add_label(self, dot, label:Text|MathTex, radius=0.5, direction_deg=45):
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

    def add_tex_label(self, dot, tex:str, radius=0.5, direction_deg=45, **kwargs)-> MathTex:
        r"""
        Usage:
        ```python
        >>> from manim_euclid import Blueprint
        >>> import manim as mn
        >>> def draw():
        ...     x_range = [0, 3]; y_range = [0, 3.5]
        ...     grid = Blueprint.make_axis(x_range, y_range)
        ...     bp = Blueprint(grid, add_grid=True)
        ...     dA = bp.draw_point( 2+3j )
        ...     label = bp.add_tex_label(dA, r"\alpha", **{"fill_color": mn.RED})
        ...     ilabel = bp.add_tex_label(dA, f"2 + i3", radius=0.5, direction_deg=180)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "BlueprintAddTexLabel")
        >>> img.is_file()
        TRUE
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

        """
        style = STYLE.label
        label_config = merge(style, kwargs).to_dict()
        label = MathTex(tex, **label_config)
        return self.add_label(dot, label, radius, direction_deg)

    def add_text_label(self, dot, text:str, radius=0.5, direction_deg=45, **kwargs)-> Text:
        style = STYLE.label
        label_config = merge(style, kwargs).to_dict()
        label = Text(text, **label_config)
        return self.add_label(dot, label, radius, direction_deg)




    def get_scene(self):
        """

        Returns
        -------
        Scene:
            the ready-to-render scence
        """
        return self.scene


    @staticmethod
    def make_axis(x_range, y_range, extend=0.5, extend_x=None, extend_y = None,
                  length_ratio=1, add_coordinates=False, tips=False) -> ComplexPlane:
        """Usage:

        ```python
        >>> def construct() -> Scene:
        ...     grid = Blueprint.make_axis([2,4], [3,5])
        ...     bp = Blueprint(grid, add_grid=True)
        ...     return bp.get_scene()
        >>> img = render_manim_image(construct, "MakeAxis")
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
        length_ratio:
            Ration of x:y, default 1
        add_coordinates:
            also add coodinates to the plan?
        tips:
            show tips?

        Returns
        -------
        ComplexPlane
        """
        x_length = x_range[1] - x_range[0]
        y_length = y_range[1] - y_range[0]
        _x_range = [*x_range]
        _y_range = [*y_range]
        grid = ComplexPlane(
            x_range=[*x_range, 1], x_length=x_length * length_ratio,
            y_range=[*y_range, 1], y_length=y_length * length_ratio,
            x_axis_config=STYLE.axis,
            y_axis_config=STYLE.axis,
            tips=tips
        )
        if add_coordinates:
            grid.add_coordinates()
        return grid

    pass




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
    ...     img = render_manim_image(lambda : SquareToCircle(), "SquareToCircle")
    >>> img.is_file()
    True
    >>>
    ```

    Parameters
    ----------
    scene_fn:
        a function, which return a Manim Scene

    log_level:
        Log level for Manim

    Returns
    -------
    Path:
        Path to generated image
    """
    manim_config = {
        "pixel_width": 1280,
        "pixel_height": 720,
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




