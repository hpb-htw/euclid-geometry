import os
import logging
from pathlib import Path
from typing import Callable, Sequence

from .style import STYLE, merge
from .blueprint import Blueprint, LabelPosition, TShape

from manim import *

import numpy as np

Z_INDEX_DOT = 10
Z_INDEX_LABEL = 5

# environ variable to set if also write png 
_WRITE_PNG = "MNE_WRITE_PNG"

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

    Low-level mapping is done in [`Blueprint`][manim_euclid.Blueprint],
    which is the attribute `bp` of `BlueprintImg`. So an author can use this class via

    ```py
    def construct(self):
        # ....
        self.bp
    ```

    if it is necessary.
    """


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
        self.camera.background_color = STYLE.scene.background_color  # ty: ignore[invalid-assignment]
        if add_grid:
            self.add(self.bp.grid)
        if add_coordinates:
            self.add(self.bp.complex_plane)
            self.add(self.bp.ticks)
        return self


    def draw_point(self, p:complex, 
                animation:type[Animation]|None=None, **kwargs) -> Dot:
        r"""
        Draws a point on the complex plane of this scene.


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
        animation
        kwargs

        Returns
        -------

        """
        dot = self.bp.map_point(p, **kwargs)
        dot.z_index = Z_INDEX_DOT
        if animation is not None:
            self.play( animation(dot) )
        else:
            self.add( dot )
        return dot

    def draw_points(self, p:list[complex], 
            animation:type[Animation]|None=None, **kwargs)-> list[Dot]:
        r"""
        Draws a list of Points on the complex plane at the same time.

        ![BlueprintDrawPoints](../zzz-media/images/BlueprintDrawPoints.png)

        ```pycon
        >>> from manim_euclid import BlueprintImg, Blueprint, render_manim_image
        >>> axis = Blueprint.make_axis([0, 5], [0,5])
        >>> points = [ i + i*1j for i in range(6)]
        >>>
        >>> class DrawPoints(BlueprintImg):
        ...     def construct(self) -> None:
        ...         self.setup_axis(axis)
        ...         self.draw_points(points)
        >>> img = render_manim_image(lambda : DrawPoints(), "BlueprintDrawPoints")
        >>> img.exists()
        True
        >>>
        ```

        Parameters
        ----------
        p
        animation
        kwargs

        Returns
        -------

        """
        dots = self.bp.map_points(p, **kwargs)
        for d in dots:
            d.z_index = Z_INDEX_DOT
        if animation is None:
            self.add( *dots )
        else:
            self.play( animation(VGroup(dots)) )
        return dots

    def draw_labeled_point(self, point:tuple[complex,str,LabelPosition|None]|tuple[complex,str],
                           animation:type[Animation]|None=None,
                           dot_kwargs:dict={}, label_kwargs:dict={}):
        r"""

        Parameters
        ----------
        point

        Returns
        -------

        """
        p = point[0]
        l = point[1]
        lp = point[2] if len(point) == 3 else LabelPosition()

        dot, label = self.bp.map_labeled_point((p, l, lp), dot_kwargs=dot_kwargs, label_kwargs=label_kwargs)
        dot.z_index = Z_INDEX_DOT
        label.z_index = Z_INDEX_LABEL
        if animation is None:
            self.add(dot, label)
        else:
            all = VGroup(dot, label)
            self.play(animation(all))
        return dot, label


    def add_label(self, dot:Dot, label:Text|MathTex,
                  position:LabelPosition=LabelPosition(),
                  animation:type[Animation]|None=None):
        """add a label next to a dot. (Low-level API to make annoying videos; Don't use it)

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
        label.z_index = Z_INDEX_LABEL
        if animation is None:
            self.add(label)
        else:
            self.play(animation(label))
        return label

    def add_tex_label(self, dot:Dot, tex:str,
                      position:LabelPosition=LabelPosition(),
                      animation: type[Animation]|None=None,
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
                       animation:type[Animation]|None=None,
                       **kwargs)-> Tex:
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
        animation
        kwargs

        Returns
        -------
        Tex
            Manim Tex Object
        """
        label = self.bp.map_text_label(dot, text, position, **kwargs)
        label.z_index = Z_INDEX_LABEL
        if animation is not None:
            self.play( animation(label) )
        else:
            self.add(label)
        return label

    def draw_labeled_points(self,
            points_with_label:Sequence[tuple[complex,str,LabelPosition|None]|tuple[complex,str]],
            animation:type[Animation]|None=None, **dot_config_kwargs):
        r"""

        ![BlueprintImgDrawLabeledPoints](../zzz-media/images/BlueprintImgDrawLabeledPoints.png)

        ```pycon
        >>> from manim import *
        >>> from manim_euclid import (BlueprintImg,
        ...                  render_manim_image,
        ...                  LabelPosition as LP)
        >>> n = 3
        >>> an_unit = 360/(n+1)
        >>> points = [ (-i + i*1j, f"P_{i}", LP(dir=an_unit*i)) for i in range(n+1)]
        >>> reverted_points = [ (i-n + i*1j, f"I_{i}")          for i in range(n+1) ]
        >>> axis = Blueprint.make_axis([-n,0], [0, n])
        >>> class Draw(BlueprintImg):
        ...     def construct(self) -> None:
        ...         self.setup_axis(axis)
        ...         self.draw_labeled_points(points, animation=FadeIn)
        ...         self.draw_labeled_points(reverted_points, animation=FadeIn)
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "BlueprintImgDrawLabeledPoints")
        >>> result.is_file()
        True
        >>>
        ```

        Parameters
        ----------
        points_with_label
        animation
        dot_config_kwargs

        Returns
        -------

        """
        labeled_dots = []
        for point in points_with_label:
            p = point[0]
            l = point[1]
            lp = point[2] if len(point) == 3 else None
            dot,label = self.bp.map_labeled_point( (p, l, lp), dot_kwargs=dot_config_kwargs)
            dot.z_index = Z_INDEX_DOT
            label.z_index = Z_INDEX_LABEL
            labeled_dot = VGroup(dot,label)
            labeled_dots.append( labeled_dot )
            if animation is None:
                self.add( labeled_dot )
        if animation:
            all_dots = VGroup( *labeled_dots )
            self.play( animation(all_dots) )
        return labeled_dots


    def draw_line(self, ab:tuple[complex,complex]|TShape,
                  k:tuple[float,float|None]|float=(0.2,None),
                  animation:type[Animation]|None=None,
                  **kwargs):
        r"""

        ![BlueprintImgDrawLine](../zzz-media/images/BlueprintImgDrawLine.png)

        ```pycon
        >>> pa = 2.5 + 3.5j; pb = 0.5 + 4.5j
        >>> axis = Blueprint.make_axis([0,3],[0,5])
        >>> class Draw(BlueprintImg):
        ...     def construct(self) -> None:
        ...         self.setup_axis(axis)
        ...         self.draw_points([pa, pb], animation=FadeIn )
        ...         self.draw_line( (pa,pb), animation=Create )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "BlueprintImgDrawLine")
        >>> result.is_file()
        True
        >>>
        ```

        Parameters
        ----------
        ab
        k
        animation
        kwargs

        Returns
        -------

        """
        _k = (0.2, None)
        if isinstance(k, float):
            _k = (k, k)
        elif isinstance(k, tuple):
            if len(k) == 1:
                _k = (k[0], k[k0])
            else:
                _k = k
        line = self.bp.map_line(ab, _k, **kwargs)
        if animation is None:
            self.add(line)
        else:
            self.play( animation(line) )
        return line

    def draw_lines(self, ab:list[tuple[complex,complex]|TShape], 
                   k:tuple[float,float|None]|float=(0.2,None),
                   animation:type[Animation]|None=None,
                   **kwargs):
        _k = (0.2, None)
        if isinstance(k, float):
            _k = (k, k)
        elif isinstance(k, tuple):
            if len(k) == 1:
                _k = (k[0], k[k0])
            else:
                _k = k
        lines = [ self.bp.map_line(l, _k, **kwargs) for l in ab ]
        if animation is None:
            self.add(*lines)
        else:
            group = VGroup(*lines)
            self.play( animation(group) )

    def draw_segment(self, ab:tuple[complex, complex], 
                animation:type[Animation]|None=None, **kwargs)-> Line:
        r"""

        ![BlueprintImgDrawSegment](../zzz-media/images/BlueprintImgDrawSegment.png)

        ```pycon
        >>> pa = 2.5 + 3.5j; pb = 0.5 + 4.5j
        >>> axis = Blueprint.make_axis([0,3],[0,5])
        >>> class Draw(BlueprintImg):
        ...     def construct(self) -> None:
        ...         self.setup_axis(axis)
        ...         self.draw_points([pa, pb], animation=FadeIn )
        ...         self.draw_segment( (pa,pb), animation=Create )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "BlueprintImgDrawSegment")
        >>> result.is_file()
        True
        >>>
        ```

        Parameters
        ----------
        ab
        animation
        kwargs

        Returns
        -------

        """
        line = self.bp.map_line(ab, (0,0), **kwargs)
        if animation is None:
            self.add(line)
        else:
            self.play(animation(line))
        return line

    def draw_segments(self, abs:list[tuple[complex,complex]],
                      animation:type[Animation]|None=None, **kwargs):
        r"""

        Parameters
        ----------
        abs
        animation
        kwargs

        Returns
        -------

        """
        segments = [ self.bp.map_line(l, (0,0), **kwargs) for l in abs ]
        if animation is None:
            self.add(*segments)
        else:
            seg_obj = VGroup(*segments)
            self.play( animation(seg_obj) )
        return segments

    def draw_vector(self, v_ab:tuple[complex,complex], 
            animation:type[Animation]|None=None, **kwargs)-> Line:
        r"""

        ![BlueprintImgDrawVector](../zzz-media/images/BlueprintImgDrawVector.png)

        ```pycon
        >>> pa = 2.5 + 3.5j; pb = 0.5 + 4.5j
        >>> axis = Blueprint.make_axis([0,3],[0,5])
        >>> class Draw(BlueprintImg):
        ...     def construct(self) -> None:
        ...         self.setup_axis(axis)
        ...         self.draw_point( 0+0j )
        ...         self.draw_points([pa, pb], animation=FadeIn )
        ...         self.draw_vector( (pa,pb), animation=FadeIn )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "BlueprintImgDrawVector")
        >>> result.is_file()
        True
        >>>
        ```

        Parameters
        ----------
        v_ab

        Returns
        -------

        """
        ab = self.bp.map_vector(v_ab, **kwargs)
        if animation is None:
            self.add(ab)
        else:
            self.play(animation(ab))
        return ab

    def draw_labeled_vector(self, v_ab:tuple[complex,complex], l:str,
                             proportion:float=0.5, position:LabelPosition=LabelPosition(),
                            animation:type[Animation]|None=None,
                            vector_style:dict={}, label_style:dict={}):
        r"""

        ![BlueprintImgDrawLabeledVector](../zzz-media/images/BlueprintImgDrawLabeledVector.png)

        ```pycon
        >>> from manim_euclid import VectorStyle, LabelStyle, LabelPosition as LP
        >>> pa = 2 + 0.5j; pb = 0.5 + 4.5j
        >>> axis = Blueprint.make_axis([0,3],[0,5])
        >>> class Draw(BlueprintImg):
        ...     def construct(self) -> None:
        ...         self.setup_axis(axis)
        ...         self.draw_point( 0+0j )
        ...         self.draw_points([pa, pb], animation=FadeIn )
        ...         vector_style = VectorStyle()
        ...         vector_style.stroke_width = 8
        ...         label_style = LabelStyle()
        ...         label_style.fill_color = "#FF0000"
        ...         self.draw_labeled_vector( (pa,pb), r"\vec{v}",
        ...                                   proportion=0.75, position=LP(0.5,80),
        ...                                   animation=FadeIn,
        ...                                   vector_style=vector_style.to_dict(),
        ...                                   label_style=label_style.to_dict()
        ...                                   )
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "BlueprintImgDrawLabeledVector")
        >>> result.is_file()
        True
        >>>
        ```

        Parameters
        ----------
        v_ab
            Vector ab
        l
            label for vector ab
        proportion
            where on vector ab should the label be placed
        position
            how should the label be placed
        animation
            how to animate the vector, None = no animation, just add to scene
        vector_style
            look-and-feel of vector
        label_style
            look-and-feel of label

        Returns
        -------

        """

        vector_style = vector_style or {}
        label_style = label_style or {}
        ab = self.bp.map_vector(v_ab, **vector_style)
        label_anchor = ab.point_from_proportion(proportion)
        label_anchor = Dot(label_anchor)
        label = self.bp.map_tex_label(label_anchor, l, position, **label_style)
        if animation is None:
            self.add(ab, label)
        else:
            vector = VGroup(ab, label)
            self.play(animation(vector))
        return ab, label


    def draw_polygon(self, points:list[complex], 
                animation:type[Animation]|None=None, **kwargs):
        r"""

        ![BlueprintImgDrawPolygon](../zzz-media/images/BlueprintImgDrawPolygon.png)

        ```pycon
        >>> import math
        >>> parts = 5
        >>> unit = (2*math.pi)/parts
        >>> l = 2.5
        >>> phi = lambda i : i*unit + math.pi/4
        >>> x = lambda i : l*math.cos(phi(i))
        >>> y = lambda i : l*math.sin(phi(i))*1j
        >>> points = [ x(i) +  y(i) for i in range(parts) ]
        >>> axis = Blueprint.make_axis([-l,l], [-l, l])
        >>> class Draw(BlueprintImg):
        ...     def construct(self) -> None:
        ...         self.setup_axis(axis)
        ...         self.draw_points(points)
        ...         self.draw_polygon(points, animation=Create)
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "BlueprintImgDrawPolygon")
        >>> result.is_file()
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
        polygon = self.bp.map_polygon(points, **kwargs)
        if animation is None:
            self.add(polygon)
        else:
            self.play( animation(polygon) )
        return polygon

    def draw_circle(self, circle:tuple[complex, complex]|TShape,
                    animation:type[Animation]|None=None, **kwargs):
        r"""

        ![BlueprintImgDrawCircle](../zzz-media/images/BlueprintImgDrawCircle.png)

        ```pycon
        >>> c = 2.5 + 2.5j
        >>> t = 0 + 0j
        >>> axix = Blueprint.make_axis([0, 5], [0, 5], length_scale=0.8)
        >>> class Draw(BlueprintImg):
        ...     def construct(self) -> None:
        ...         self.setup_axis(axix)
        ...         self.draw_circle( (c, t), animation=Create )
        ...         self.draw_points([c, t])
        ...         self.wait()
        ...
        >>> result = render_manim_image(lambda: Draw(), "BlueprintImgDrawCircle")
        >>> result.is_file()
        True
        >>>
        ```

        Parameters
        ----------
        circle
            tupel (center, through) of two complex numbers
        animation
            how to animate the circle (None = no animation, just add to scene)
        kwargs
            look-and-feel of the circle

        Returns
        -------
        """
        c = self.bp.map_circle(circle, **kwargs)
        if animation is None:
            self.add( c )
        else:
            self.play( animation(c) )
        return c

    """ #TODO: also create a PNG file do it later
    def tear_down(self) -> None:
        super().tear_down()
        if not config.save_last_frame:
            png_path = Path(self.renderer.file_writer.image_file_path)
            png_path.parent.mkdir(parents=True, exist_ok=True)
            self.renderer.camera.get_image().save(png_path)
    """
    pass

    def draw_circles(self, circles:list[tuple[complex, complex]|TShape],
                     animation:type[Animation]|None=None, **kwargs)-> list[Circle]:
        r"""

        Parameters
        ----------
        circles
        animation
        kwargs

        Returns
        -------

        """
        c = [self.bp.map_circle(ct, **kwargs) for ct in circles]
        if animation is None:
            self.add(*c)
        else:
            group = VGroup(*c)
            self.play(animation(group))
        return c

    # -------------------------------------
    def _also_write_png(self):
        self.renderer.update_frame(self)
        fw = self.renderer.file_writer
        #img_dir = Path(config.get_dir("images_dir", scene_name=fw.output_name))
        img_dir = Path(config.media_dir) / "images"
        img_dir.mkdir(parents=True, exist_ok=True)
        out = img_dir / f"{fw.output_name}.png"
        self.renderer.camera.get_image().save(out)  # ty: ignore[missing-union-attribute]

    def tear_down(self):
        super().tear_down()
        write_png = os.environ.get(_WRITE_PNG)
        print("GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG", write_png)
        if write_png is not None:
            self._also_write_png()
        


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
    ...         a = self.bp.map_point( 1 + 3j)
    ...         b = self.bp.map_point(-1 + 4j)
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
    ...     img = render_manim_image(lambda : SquareToCircle(), "BlueprintImgSquareToCircle")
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

