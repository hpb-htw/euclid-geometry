# this class is a drop-in replacement for the deprecated BlueprintImage
import logging
from pathlib import Path
from typing import Callable, NamedTuple

from .style import STYLE, merge
from .blueprint import Blueprint

from manim import *

import numpy as np

class LabelPosition(NamedTuple):
    r"""
    describes the position of a label relative to a dot

    Attributes
    ----------
    dir: float
        Direction in degrees from the center of the dot (0° = +x, 90° = +y, counterclockwise)
    r: float
        euclidian distance to the center of the dot
    """
    r: float = 0.5
    dir:float=45



class BlueprintImg(Scene):

    def setup_axis(self, axis:tuple[ComplexPlane, VGroup], add_coordinates=False, add_grid=True):
        r"""

        the axis can be obtained by [`Blueprint.make_axis`][manim_euclid.Blueprint.make_axis]

        Parameters
        ----------
        axis
            defines the bounding box of the complex plan
        add_coordinates
            add coordinates label to the result image/video
        add_grid
            add grid to the result image/video

        Returns
        -------

        """
        self.bp = Blueprint(axis)
        self.camera.background_color = STYLE.scene.background_color
        if add_grid:
            self.add(self.bp.grid)
        if add_coordinates:
            self.add(self.bp.complex_plane)
            self.add(self.bp.ticks)
        return self


    def draw_point(self, p:complex, animation:Animation=None, **kwargs) -> Dot:
        r"""
        Draws a point on the complex plane of this scene.
        See [`Bluepint.draw_point`][manim_euclid.Blueprint.draw_point]

        Parameters
        ----------
        p
        animation
        kwargs

        Returns
        -------

        """
        dot = self.bp.draw_point(p, **kwargs)
        if animation is not None:
            self.play( animation(dot) )
        else:
            self.add( dot )
        return dot

    def draw_points(self, *p:complex, **kwargs)-> list[Dot]:
        r"""
        Draws a list of Points on the complex plane at the same time.
        See [`Bluepint.draw_points`][manim_euclid.Blueprint.draw_points]
        Parameters
        ----------
        p
        kwargs

        Returns
        -------

        """
        dots = self.bp.draw_points(*p, **kwargs)
        self.play( FadeIn(VGroup(dots)) )
        return dots

    def add_label(self, dot:Dot, label:Text|MathTex,
                  position:LabelPosition=LabelPosition(),
                  animation:Animation=None):
        """add a label next to a dot.

        Usage:

        <video controls width="100%">
            <source src="../zzz-media/videos/2160p30/BlueprintImgAddLabel.mp4" type="video/mp4">
        </video>


        ```pycon
        >>> from manim_euclid import (BlueprintImg, Blueprint, STYLE,
        ...                  render_manim_image,
        ...                  LabelPosition as LP)
        >>> axis = Blueprint.make_axis([0, 3], [0, 3])
        >>> p = 1.5 + 1.5j
        >>> class AddLabel(BlueprintImg):
        ...     def construct(self) -> None:
        ...         self.setup_axis(axis)
        ...         d = self.draw_point(p)
        ...         style = STYLE.label
        ...         mnLabel = MathTex("P", **style.to_dict())
        ...         partes = 5
        ...         an_unit = 360 / partes
        ...         for i in range(0, partes):
        ...             # label moves around point
        ...             an = i * an_unit
        ...             l = self.add_label(d, mnLabel, position=LP(0.5, an), animation=FadeIn)
        ...         self.wait()
        >>> video = render_manim_scene(lambda: AddLabel(), "BlueprintImgAddLabel")
        >>> video.is_file()
        True
        >>>
        ```


        Parameters
        ----------
        dot
            a Manim Dot
        label
            a Manim Label
        position
            position of the label relative to center of dot
        animation

        Returns
        -------
        the label
        """
        x_dir = np.cos(np.deg2rad(position.dir))
        y_dir = np.sin(np.deg2rad(position.dir))
        offset = position.r * np.array([x_dir, y_dir, 0])
        label.move_to(dot.get_center() + offset)
        if animation is None:
            self.add(label)
        else:
            self.play(animation(label))
        return label

    def add_tex_label(self, dot:Dot, tex:str,
                      position:LabelPosition=LabelPosition(),
                      animation: Animation=None,
                      **kwargs)-> MathTex:
        r"""

        ![Blueprint.add_tex_label](../zzz-media/images/BlueprintImgAddTexLabel.png)

        Usage:
        ```pycon
        >>> from manim import *
        >>> from manim_euclid import (BlueprintImg, Blueprint, STYLE,
        ...                  render_manim_image,
        ...                  LabelPosition as LP)
        >>> x_range = [0, 3]; y_range = [0, 3.5]
        >>> axis = Blueprint.make_axis(x_range, y_range)
        >>> p = 2+3j
        >>> class Draw(BlueprintImg):
        ...     def construct(self) -> None:
        ...         self.setup_axis(axis)
        ...         d = self.draw_point(p)
        ...         self.add_tex_label(d, r"\alpha", position=LP(0.5, 45), **{"fill_color": RED})
        ...         self.add_tex_label(d, f"2 + 3i", position=LP(1  ,180), animation=Create)

        >>> img = render_manim_image(lambda: Draw(), "BlueprintImgAddTexLabel")
        >>> img.is_file()
        True
        >>>
        ```

        Parameters
        ----------
        dot
        tex
        position
        animation
        kwargs

        Returns
        -------
        MathTeX
        """
        style = STYLE.label
        label_config = merge(style, kwargs).to_dict()
        label = MathTex(tex, **label_config)
        return self.add_label(dot, label, position=position, animation=animation)

    def add_text_label(self, dot:Dot, text:str,
                       position:LabelPosition=LabelPosition(),
                       animation:Animation=None,
                       **kwargs)-> Text:
        r"""
        Add mixed label next to a Manim Dot

        ![BlueprintAddTextLabel](../zzz-media/images/BlueprintImgAddTextLabel.png)

        Usage:

        ```pycon
        >>> from manim import *
        >>> from manim_euclid import (BlueprintImg, Blueprint, STYLE,
        ...                  render_manim_image,
        ...                  LabelPosition as LP)
        >>> x_range = [0, 3]; y_range = [0, 3.5]
        >>> axis = Blueprint.make_axis(x_range, y_range)
        >>> p = 2+3j
        >>> class Draw(BlueprintImg):
        ...     def construct(self) -> None:
        ...         self.setup_axis(axis)
        ...         d = self.draw_point(p)
        ...         self.add_text_label(d, r"Pkt mit Beschriftung: $\alpha$",
        ...                             position=LP(0.5, 90), **{"fill_color": RED})
        ...         self.add_text_label(d, r"Koordinaten: $2 + 3i$",
        ...                             position=LP(2  ,180), animation=Create)
        ...         self.wait()
        >>> img = render_manim_image(lambda: Draw(), "BlueprintImgAddTextLabel")
        >>> img.is_file()
        True
        >>>
        ```

        Parameters
        ----------
        dot
        text
        position
        kwargs

        Returns
        -------
        Tex
            Manim Tex Object
        """
        style = STYLE.label
        label_config = merge(style, kwargs).to_dict()
        label = Tex(text, **label_config)
        return self.add_label(dot, label, position=position, animation=animation)

    pass





def render_manim_scene(scene_fn:Callable, output_file:str, log_level=logging.WARNING)-> Path:
    r"""Rendern a Manim-Scene to video.
    This function can only apply Manim configuration in the scene,
    which is newly created in `scence_fn`.

    <!-- ![BlueprintImgRenderManimScene](../zzz-media/videos/2160p30/BlueprintImgRenderManimScene.mp4) -->
    <video controls width="100%">
        <source src="../zzz-media/videos/2160p30/BlueprintImgRenderManimScene.mp4" type="video/mp4">
    </video>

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
    ...         self.setup_background()
    ...         self.initial_grid()
    ...         self.draw()
    ...         self.wait()
    >>> img = render_manim_scene(lambda : DrawPoints(), "BlueprintImgRenderManimScene")
    >>> img.exists()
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
        "write_to_movie" : True,
        "use_opengl_renderer": False,
        "progress_bar": "none",  # or "none" to disable progress bar
        "output_file": output_file
    }
    manim_logger = logging.getLogger("manim")
    manim_log_level = manim_logger.getEffectiveLevel()
    try:
        manim_logger.setLevel(log_level)
        with tempconfig(manim_config) :
            scene = scene_fn()
            scene.render()
        return scene.renderer.file_writer.movie_file_path
    finally:
        manim_logger.setLevel(manim_log_level)




