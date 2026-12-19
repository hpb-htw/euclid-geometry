import os
import logging
from pathlib import Path
from typing import Callable, Sequence, Self

from .style import STYLE
from .blueprint import Blueprint, LabelPosition, TShape
from .blueprint_canvas import BlueprintCanvas, Z_INDEX_DOT, Z_INDEX_LABEL, LabelT, LabeledPoint

from manim import *

# environ variable to set if also write png 
_WRITE_PNG = "MNE_WRITE_PNG"

Animator = Callable[..., Animation]

class BlueprintImg(Scene):
    r"""
    This class should be the drop-in replacement for class `Scene` of Manim.
    It provides high-level methods to *draw* geometric objects on a plan.

    It can be used in combination with a geometry engine, for example the package `euclid-geometry`,
    which does the calculation operations in geometry and produces data (points, lines, circle, etc.).

    ```py
    # construct you geometry
    # results are points, lines, circles
    axis = Blueprint.make_axis([0,3],[0,5])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            # call methods to draw points, lines, circles, ect.
    ```

    Methods of this class should cover most common drawing situations,
    so that an author doesn't have to do low-level mapping from complex numbers (data) to
    Manim Dot(representation of data) himself.

    The drawing is done by [`BlueprintCanvas`][manim_euclid.BlueprintCanvas].
    Low-level mapping is done in [`Blueprint`][manim_euclid.Blueprint],
    which is the attribute `bp` of `BlueprintImg`. So an author can use this class via

    ```py
    def construct(self):
        # ....
        self.bp
    ```

    if it is necessary.
    """

    def setup_axis(self, axis:tuple[ComplexPlane, VGroup],
                         add_coordinates:bool=False,
                         add_grid:bool=True) -> Self:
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
        self
        """
        self.canvas = BlueprintCanvas(self, axis, add_coordinates, add_grid)
        self.bp = self.canvas.bp
        return self

    def draw_point(self, p:complex, animation:type[Animation]|None=None, **kwargs) -> Self:
        r"""
        Draws a point on the complex plane of this scene.

        <video controls 
            poster="../../zzz-media/images/BlueprintDrawPoint.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintDrawPoint.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_img_test.py:BlueprintDrawPoint"
        ```

        Parameters
        ----------
        p
        animation
        kwargs

        Returns
        -------
        self
        """
        self.canvas.draw_point(p, animation, **kwargs)
        return self

    def draw_points(self, p:Sequence[complex], animation:type[Animation]|None=None, **kwargs) -> Self:
        r"""
        Draws a list of Points on the complex plane at the same time.

        <video controls 
            poster="../../zzz-media/images/BlueprintImgDrawPoints.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintImgDrawPoints.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_img_test.py:BlueprintImgDrawPoints"
        ```

        Parameters
        ----------
        p
        animation
        kwargs

        Returns
        -------
        self
        """
        self.canvas.draw_points(p, animation, **kwargs)
        return self

    def draw_labeled_point(self, point:LabeledPoint, 
                                 animation:type[Animation]|None=None, 
                                 dot_kwargs:dict = {}, 
                                 label_kwargs:dict = {}) -> Self:
        r"""
        <video controls 
            poster="../../zzz-media/images/BlueprintImgDrawLabeledPoint.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintImgDrawLabeledPoint.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_img_test.py:BlueprintImgDrawLabeledPoint"
        ```

        Parameters
        ----------
        point:
            * Point to be drawn
            * Its label
            * Position of its label, `None` per default. Length in position is scene unit
        animation:
            Manim Animation if any
        dot_kwargs:
            L&F for drawn dots

        Returns
        -------
        self
        """
        self.canvas.draw_labeled_point(point, animation, dot_kwargs, label_kwargs)
        return self

    def draw_labeled_points(self, labeled_points: Sequence[LabeledPoint], 
                                  animation:type[Animation]|None=None, 
                                  **dot_config_kwargs) -> Self:
        r"""
        <video controls 
            poster="../../zzz-media/images/BlueprintImgDrawLabeledPoints.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintImgDrawLabeledPoints.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_img_test.py:BlueprintImgDrawLabeledPoints"
        ```

        Parameters
        ----------
        labeled_points:
            the length in `LabelPosition` is scene units
        animation:
        dot_config_kwargs:
            L&F of drawn points

        Returns
        -------
        self
        """
        self.canvas.draw_labeled_points(labeled_points, animation, **dot_config_kwargs)
        return self

    def add_label(self, dot:Dot, 
                        label:LabelT, 
                        position:LabelPosition=LabelPosition(), 
                        animation:type[Animation]|None=None) -> LabelT:
        r"""
        add a label next to a dot. (Low-level API to make annoying videos; Don't use it)

        Usage:

        <video controls 
            poster="../../zzz-media/images/BlueprintImgAddLabel.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintImgAddLabel.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_img_test.py:BlueprintImgAddLabel"
        ```

        Parameters
        ----------
        dot
            a Manim Dot
        label
            a Manim Label
        position
            position of the label relative to center of dot, in scene units
        animation

        Returns
        -------
        the label
        """
        return self.canvas.add_label(dot, label, position, animation)

    def add_tex_label(self, dot:Dot, 
                            tex:str, position:LabelPosition=LabelPosition(), 
                            animation:type[Animation]|None=None, 
                            **kwargs) -> MathTex:
        r"""
        <video controls 
            poster="../../zzz-media/images/BlueprintImgAddTexLabel.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintImgAddTexLabel.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_img_test.py:BlueprintImgAddTexLabel"
        ```

        Parameters
        ----------
        dot
        tex
        position:
            length in Position is scene units
        animation
        kwargs

        Returns
        -------
        MathTeX
        """
        return self.canvas.add_tex_label(dot, tex, position, animation, **kwargs)

    def add_text_label(self, dot:Dot, text:str, position:LabelPosition=LabelPosition(), animation:type[Animation]|None=None, **kwargs) -> Tex:
        r"""
        Add mixed label next to a Manim Dot

        <video controls 
            poster="../../zzz-media/images/BlueprintImgAddTextLabel.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintImgAddTextLabel.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_img_test.py:BlueprintImgAddTextLabel"
        ```

        Parameters
        ----------
        dot:
        text:
        position:
            length in `position` is in Scene Units. 
            That means `position.r` is interpreted as **absolute** value (calculated *without* taking care of axis's length scale)!
        animation:
        kwargs:
            forwards to constructor of `Tex`-label

        Returns
        -------
        Tex
            Manim Tex Object
        """
        return self.canvas.add_text_label(dot, text, position, animation, **kwargs)

    def draw_label(self, pt:complex, 
                         label:str, 
                         position:LabelPosition=LabelPosition(), 
                         animation:type[Animation]|None=None, 
                         **label_kwargs) -> Self:
        r"""
        Draws a Tex-String as label at the given point with relative position.
        This method is useful to draw multiple labels around a given point.

        The example below shows some labels with difference `LP` values around the given point.

        ![BlueprintImgDrawLabel](../zzz-media/images/BlueprintImgDrawLabel.png)

        ```python
        --8<-- "blueprint_img_test.py:BlueprintImgDrawLabel"
        ```

        Parameters
        ----------
        pt : complex
            where to draw label
        label : str
            content of label
        position : LabelPosition, optional
            relative position to `pt`, in axis units.
        animation : type[Animation] | None, optional
            Manim Animation, if any

        Returns
        -------
        self:
            this object itself
        """
        self.canvas.draw_label(pt, label, position, animation, **label_kwargs)
        return self

    def draw_line(self, ab:tuple[complex,complex]|TShape, 
                        k:tuple[float,float]|float=0.2, 
                        k_is_relative=True, 
                        animation:type[Animation]|None=None, **kwargs) -> Self:
        r"""
        Bei default k is relative:

        <video controls 
            poster="../../zzz-media/images/BlueprintImgDrawLine.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintImgDrawLine.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_img_test.py:BlueprintImgDrawLine"
        ```

        Set k to absolute:

        <video controls 
            poster="../../zzz-media/images/BlueprintImgDrawLineKNotRelative.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintImgDrawLineKNotRelative.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_img_test.py:BlueprintImgDrawLineKNotRelative"
        ```

        Parameters
        ----------
        ab
            drawn line
        k
            extension at each endpoint, see `k_is_relative`.
        k_is_relative
            if True an amount of `k_{0,1}*length(p_ab)` are added to each endpoints of p_ab
            if False an amount of `k_{0,1}*norm(p_ab)` length units along `p_ab` are added to each endpoints of p_ab
        animation
            animation to draw the line. None = no animation
        kwargs
            forwarding to [`Blueprint.map_line`][manim_euclid.Blueprint.map_line]

        Returns
        -------
        self
        """
        self.canvas.draw_line(ab, k, k_is_relative, animation, **kwargs)
        return self

    def draw_lines(self, ab:list[tuple[complex,complex]|TShape], 
                         k:tuple[float,float]|float=0.2, 
                         k_is_relative=True, 
                         animation:type[Animation]|None=None, 
                         **kwargs) -> Self:
        r"""
        Draws a list of lines at the same time.

        <video controls 
            poster="../../zzz-media/images/BlueprintImgDrawLines.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintImgDrawLines.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_img_test.py:BlueprintImgDrawLines"
        ```

        Parameters
        ----------
        ab
        k
        k_is_relative
        animation

        Returns
        -------
        self
        """
        self.canvas.draw_lines(ab, k, k_is_relative, animation, **kwargs)
        return self

    def draw_segment(self, segment:tuple[complex,complex]|TShape, 
                           animation:type[Animation]|None=None, 
                           **kwargs) -> Self:
        r"""
        <video controls 
            poster="../../zzz-media/images/BlueprintImgDrawSegment.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintImgDrawSegment.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_img_test.py:BlueprintImgDrawSegment"
        ```

        Parameters
        ----------
        segment
        animation
        kwargs

        Returns
        -------
        self
        """
        self.canvas.draw_segment(segment, animation, **kwargs)
        return self

    def draw_segments(self, segments:list[tuple[complex,complex]|TShape], 
                            animation:type[Animation]|None=None, 
                            **kwargs) -> Self:
        r"""
        <video controls 
            poster="../../zzz-media/images/BlueprintImgDrawSegments.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintImgDrawSegments.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_img_test.py:BlueprintImgDrawSegments"
        ```

        Parameters
        ----------
        segments
        animation
        kwargs

        Returns
        -------
        self
        """
        self.canvas.draw_segments(segments, animation, **kwargs)
        return self

    def draw_vector(self, v_ab:tuple[complex,complex]|TShape, 
                          animation:type[Animation]|None=None, 
                          **kwargs) -> Self:
        r"""
        <video controls 
            poster="../../zzz-media/images/BlueprintImgDrawVector.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintImgDrawVector.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_img_test.py:BlueprintImgDrawVector"
        ```

        Parameters
        ----------
        v_ab
        animation
        kwargs
            L&F of vector

        Returns
        -------
        self
        """
        self.canvas.draw_vector(v_ab, animation, **kwargs)
        return self

    def draw_labeled_vector(self, v_ab:tuple[complex,complex]|TShape, l:str, 
                                  proportion:float=0.5, position:LabelPosition=LabelPosition(), 
                                  animation:type[Animation]|None=None, 
                                  vector_style:dict|None=None, 
                                  label_style:dict|None=None) -> Self:
        r"""
        <video controls 
            poster="../../zzz-media/images/BlueprintImgDrawLabeledVector.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintImgDrawLabeledVector.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_img_test.py:BlueprintImgDrawLabeledVector"
        ```

        Parameters
        ----------
        v_ab
            Vector ab
        l
            label for vector ab
        proportion
            where on vector ab should the label be placed
        position:
            how should the label be placed. Length in `position` is in Scene Units.
        animation
            how to animate the vector, None = no animation, just add to scene
        vector_style
            look-and-feel of vector
        label_style
            look-and-feel of label

        Returns
        -------
        self
        """
        self.canvas.draw_labeled_vector(v_ab, l, proportion, position, animation, vector_style, label_style)
        return self

    def draw_polygon(self, points:Sequence[complex], animation:type[Animation]|None=None, **kwargs) -> Self:
        r"""
        <video controls 
            poster="../../zzz-media/images/BlueprintImgDrawPolygon.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintImgDrawPolygon.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_img_test.py:BlueprintImgDrawPolygon"
        ```

        Parameters
        ----------
        points
        animation
        **kwargs

        Returns
        -------
        self
        """
        self.canvas.draw_polygon(points, animation, **kwargs)
        return self

    def draw_circle(self, circle:tuple[complex,complex]|TShape, 
                          animation:type[Animation]|None=None, 
                          **kwargs) -> Self:
        r"""
        <video controls 
            poster="../../zzz-media/images/BlueprintImgDrawCircle.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintImgDrawCircle.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_img_test.py:BlueprintImgDrawCircle"
        ```

        Parameters
        ----------
        circle
            tupel (center, through) of two complex numbers
        animation
            how to animate the circle (None = no animation, just add to scene)
        **kwargs
            look-and-feel of the circle

        Returns
        -------
        self
        """
        self.canvas.draw_circle(circle, animation, **kwargs)
        return self

    def draw_circles(self, circles:Sequence[tuple[complex,complex]|TShape], 
                           animation:type[Animation]|None=None, 
                           **kwargs) -> Self:
        r"""
        <video controls 
            poster="../../zzz-media/images/BlueprintImgDrawCircles.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintImgDrawCircles.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_img_test.py:BlueprintImgDrawCircles"
        ```

        Parameters
        ----------
        circles
        animation
        kwargs

        Returns
        -------
        self
        """
        self.canvas.draw_circles(circles, animation, **kwargs)
        return self

    def draw_compass(self, circle:tuple[complex,complex]|TShape, 
                           d:float|tuple[float,float], 
                           draw_arrow_at_position:float=-1, 
                           animation_time:float=0, 
                           compass_style:dict|None=None, 
                           arrow_style:dict|None=None) -> Self:
        r"""
        Draw a compass trace with center point and through a point.
        The arc is drawn at constant speed over `animation_time` seconds, after a short pause of 0.125 s.

        To calculate `animation_time` for each arc, so that they are drawn with the same angular speed, use:

        ```
        animation_time = abs(d[0] + d[1]) / omega
        # if d is a float:
        animation_time = 2 * abs(d) / omega
        ```

        with `omega` is the angular speed in degrees per second.

        <video controls 
            poster="../../zzz-media/images/BlueprintImgDrawCompass.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintImgDrawCompass.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_img_test.py:BlueprintImgDrawCompass"
        ```

        Parameters
        ----------
        circle : tuple[complex,complex]
            defines the center and through point of the compass arc
        d : float | tuple[float,float]
            Angles in degrees by which the trace extends before and after the
            through point. A float is used for both.
            Positive values draw counterclockwise, negative values draw clockwise.
            In a tuple `(before, after)`, both values should have the same sign,
            otherwise the arc may not pass through the through point.
        draw_arrow_at_position: float
            if 0 <= `draw_arrow_at_position` <= 1 also draw the arrow of the compass from
            center to the position in the compass trace. Zero == start-point of the trace, 
            1 == end-point of the trace.
        animation_time : float, optional
            how long does the animation take, zero or negative means no animation
        compass_style : dict, optional
            if the argument is empty, `STYLE.compass` is used for look-and-feel
        arrow_style : dict, optional
            if the argument is empty, `STYLE.compass_arrow` is used for look and feel of arrow

        Returns
        -------
        self
        """
        self.canvas.draw_compass(circle, d, draw_arrow_at_position, animation_time, compass_style, arrow_style)
        return self

    # -------------------------------------
    # render image
    # -------------------------------------
    def _also_write_png(self):
        self.renderer.update_frame(self)
        png_path = Path(self.renderer.file_writer.image_file_path)
        manim_logger = logging.getLogger("manim")
        manim_logger.info(f"Image file '{png_path}'")
        png_path.parent.mkdir(parents=True, exist_ok=True)
        self.renderer.camera.get_image().save(png_path) # ty: ignore[missing-union-attribute]

    def tear_down(self):
        super().tear_down()
        write_png = os.environ.get(_WRITE_PNG)
        if (write_png is not None) :
            manim_logger = logging.getLogger("manim")
            if (not config.save_last_frame):
                manim_logger.info(f"Also create png")
                self._also_write_png()
            else:
                manim_logger.info(f"Manim is configured to write png: config.save_last_frame={config.save_last_frame}")


def render_manim_scene(scene_fn:Callable,
                       output_file:str,
                       log_level=logging.INFO)-> Path:
    r"""Rendern a Manim-Scene to video.


    <video poster="../../zzz-media/images/BlueprintImgTestRenderManimScene.png"
        controls width="100%">
        <source src="../zzz-media/videos/BlueprintImgTestRenderManimScene.mp4" type="video/mp4">
    </video>

    ```python
    --8<-- "blueprint_img_test.py:BlueprintImgTestRenderManimScene"
    ```

    Parameters
    ----------
    scene_fn:
        a function, which return a Manim Scene

    output_file:
        path to the result file

    log_level:
        Log level for Manim

    Returns
    -------
    Path:
        Path to generated file
    """
    manim_config = {
        "pixel_width": 1920,
        "pixel_height": 1080,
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
        with tempconfig(manim_config):
            scene = scene_fn()
            scene.render()
        return scene.renderer.file_writer.movie_file_path
    finally:
        manim_logger.setLevel(manim_log_level)


def render_manim_image(scene_fn:Callable, output_file:str, log_level=logging.INFO)-> Path:
    r"""Rendern a Manim-Scene to image.
    This function can only apply Manim configuration in the scene,
    which is newly created in `scene_fn`.

    ```python
    --8<-- "blueprint_img_test.py:BlueprintImgRenderManimImage"
    ```

    ![BlueprintImgRenderManimImage](../zzz-media/images/BlueprintImgRenderManimImage.png)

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
        "pixel_width": 1920,
        "pixel_height": 1080,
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