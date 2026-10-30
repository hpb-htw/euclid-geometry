from contextlib import contextmanager
from typing import Final

from manim import tempconfig
import logging
from pathlib import Path
from collections.abc import Generator
import manim as mm


class Blueprint:
    """helper class to generate MObject in conjunction with a NumberPlane
    """

    def __init__(self):
        pass

    pass


#: Default (optical) style for some elements
STYLE:Final = {
    "scene": {
        "background_color": "#CCCCCC"
    },
    #: STYLE for points
    "dot": {
        "fill_color": mm.WHITE,
        "stroke_color": mm.BLACK,
        "stroke_width": 1,
        "radius": 0.025
    },
    #: STYLE for construction line (most lines are construction line)
    "cline": {
        "fill_color": mm.TEAL_C,
        "stroke_color": mm.TEAL_C,
        "stroke_width": 2,
        "me": {
            "add": 0.2
        }
    },
    #: label
    "label": {
        "color": mm.BLACK,
        "font_size": 24
    },
    #: axis
    "axis": {
        "stroke_width": 0.8,
        "stroke_color": mm.BLACK,
        "font_size": 24,
        "decimal_number_config": {"color": mm.BLACK},
        "include_ticks": True,
    },
    "background_line_style": {
        "stroke_color": mm.BLACK
    }
}



def render_manim_image(scene_cls, log_level=logging.WARNING)-> Path:
    r"""Rendern a Manim-Scene to image

    ```python
    >>> from manim_euclid import render_manim_image
    >>> from manim import *
    >>> class SquareToCircle(Scene):
    ...     def construct(self):
    ...         self.camera.background_color = STYLE["scene"]["background_color"]
    ...         circle = Circle().scale(0.5)
    ...         circle.set_fill(PINK, opacity=0.5)
    ...
    ...         square = Square().scale(0.5)
    ...         square.rotate(PI / 4)
    ...
    ...         self.play(Create(square))
    ...         self.play(Transform(square, circle))
    >>> customized_style = {"scene": {"background_color": "#7bb4ff"}}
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



@contextmanager
def styling(temp: dict[str,any])-> Generator[None,None,None]:
    """ temporary modifies the global ``STYLE`` object using a context manager.

    Inside the ``with`` statement, the modified config will be used.  After
    context manager exits, the config will be restored to its original state.
    Example::

    ```python
    my_style = {
        "dot": {
            "fill_color": RED
        }
    }
    with styling(my_style):
        scene = MyScene()
        scene.render()
    ```

    :return:
    """
    global STYLE
    original = STYLE.copy()
    temp = {k: v for k, v in temp.items() if k in original}
    STYLE.update(temp)
    try:
        yield
    finally:
        STYLE.update(original)
