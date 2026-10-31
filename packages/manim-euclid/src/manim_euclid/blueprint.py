import logging
from pathlib import Path

from manim import tempconfig, Dot, Scene


class Blueprint:
    """helper class to generate MObject in conjunction with a NumberPlane
    Usage:

    ```python
    >>> from manim_euclid import Blueprint
    >>> import manim as mn
    >>> class BP_ConstructorConcept(Scene):
    ...     def construct(self) -> None:
    ...         bp = Blueprint(self)
    ...         bp.draw_point( 2+3j )
    ...         bp.draw_point( 4+5j )
    >>> img = render_manim_image(BP_ConstructorConcept)
    >>> img.is_file()
    True
    >>>
    ```

    """

    def __init__(self, scene: Scene):
        self.scene = scene
        pass

    def draw_point(self, p:complex)-> Dot:
        pass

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
    try:
        manim_logger.setLevel(log_level)
        with tempconfig(manim_config):
            scene = scene_cls()
            scene.render()
        return scene.renderer.file_writer.image_file_path
    finally:
        manim_logger.setLevel(manim_log_level)




