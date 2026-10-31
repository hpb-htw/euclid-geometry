import logging
import re
from pathlib import Path

from manim import *

from .style import STYLE, merge


class Blueprint:
    """helper class to generate MObject in conjunction with a NumberPlane"""

    def __init__(self, scene: Scene, grid:ComplexPlane):
        """Create a Blueprint in a Scene

        Usage:
        ```python
        >>> from manim_euclid import Blueprint
        >>> import manim as mn
        >>>
        >>> x_range = [2, 4]; y_range = [3, 5]
        >>> grid = Blueprint.make_axis(x_range, y_range)
        >>>
        >>> class BlueprintConstructor(Scene):
        ...     def construct(self) -> None:
        ...         bp = Blueprint(self, grid)
        ...         bp.draw_point( 2+3j )
        ...         bp.draw_point( 4+5j )
        ...         self.add(grid.get_axes())
        >>> img = render_manim_image(BlueprintConstructor)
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
        self.scene = scene
        scene.camera.background_color = STYLE.scene.background_color
        self.grid = grid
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



    @staticmethod
    def make_axis(x_range, y_range, length_ratio=1, add_coordinates=False, tips=False) -> ComplexPlane:
        """Usage:

        ```python
        >>> class MakeAxis(Scene):
        ...     def construct(self) -> None:
        ...         grid = Blueprint.make_axis([2,4], [3,5])
        ...         self.add(grid)
        >>> img = render_manim_image(MakeAxis)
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




def render_manim_image(scene_cls, log_level=logging.WARNING)-> Path:
    r"""Rendern a Manim-Scene to image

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
    ...     img = render_manim_image(SquareToCircle)
    >>> img.is_file()
    True
    >>>
    ```

    Parameters
    ----------
    scene_cls:
        a Manim Scene Class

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
    }
    manim_logger = logging.getLogger("manim")
    manim_log_level = manim_logger.getEffectiveLevel()
    pattern = re.compile(r"_ManimCE_v\d+(?:\.\d+)*")
    try:
        manim_logger.setLevel(log_level)
        with tempconfig(manim_config):
            scene = scene_cls()
            scene.render()
        image_with_manim_version = scene.renderer.file_writer.image_file_path
        image  = image_with_manim_version.rename(
            image_with_manim_version.with_name(
                pattern.sub("", image_with_manim_version.name))
        )
        return image
    finally:
        manim_logger.setLevel(manim_log_level)




