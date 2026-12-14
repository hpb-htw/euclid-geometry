import os
import logging
from pathlib import Path
from typing import Callable, Sequence, Self, TypeVar

from .style import STYLE, merge
from .blueprint import Blueprint, LabelPosition, TShape

from manim import *

import numpy as np

Z_INDEX_DOT = 10
Z_INDEX_LABEL = 15

# environ variable to set if also write png 
_WRITE_PNG = "MNE_WRITE_PNG"

LabelT = TypeVar("LabelT", bound=Text | MathTex)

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
        self.bp = Blueprint(axis)
        self.camera.background_color = STYLE.scene.background_color  # ty: ignore[invalid-assignment]        
        if add_grid:
            self.add(self.bp.grid)
        if add_coordinates:
            self.add(self.bp.complex_plane)
            self.add(self.bp.ticks)
        return self


    def draw_point(self, p:complex, 
                         animation:type[Animation]|None=None, 
                         **kwargs)  -> Self:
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
        dot = self.bp.map_point(p, **kwargs)
        dot.z_index = Z_INDEX_DOT
        if animation is not None:
            self.play( animation(dot) )
        else:
            self.add( dot )
        return self

    def draw_points(self, p:list[complex], 
                          animation:type[Animation]|None=None, 
                          **kwargs)  -> Self:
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
        dots = self.bp.map_points(p, **kwargs)
        for d in dots:
            d.z_index = Z_INDEX_DOT
        if animation is None:
            self.add( *dots )
        else:
            self.play( animation(VGroup(*dots)) )
        return self

    def draw_labeled_point(self, point:tuple[complex,str,LabelPosition|None]|tuple[complex,str],
                                 animation:type[Animation]|None=None,
                                 dot_kwargs:dict={}, label_kwargs:dict={})  -> Self:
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
        p = point[0]
        l = point[1]
        lp = point[2] if len(point) == 3 else LabelPosition()

        dot, label = self.bp.map_labeled_point((p, l, lp), dot_kwargs=dot_kwargs, label_kwargs=label_kwargs)
        dot.set_z_index(Z_INDEX_DOT)
        label.set_z_index(Z_INDEX_LABEL)
        if animation is None:
            self.add(dot, label)
        else:
            all = VGroup(dot, label)
            self.play(animation(all))
        return self

    def draw_labeled_points(self,
            points_with_label:Sequence[tuple[complex,str,LabelPosition|None]|tuple[complex,str]],
            animation:type[Animation]|None=None, **dot_config_kwargs) -> Self:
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
        points_with_label:
            the length in `LabelPosition` is scene units
        animation:
        dot_config_kwargs:
            L&F of drawn points

        Returns
        -------
        self
        """
        labeled_dots = []
        for point in points_with_label:
            p = point[0]
            l = point[1]
            lp = point[2] if len(point) == 3 else None
            dot,label = self.bp.map_labeled_point( (p, l, lp), dot_kwargs=dot_config_kwargs)
            dot.set_z_index(Z_INDEX_DOT, family=True)
            label.set_z_index(Z_INDEX_LABEL, family=True)            
            labeled_dot = VGroup(dot,label)
            labeled_dots.append( labeled_dot )
            if animation is None:
                self.add( dot )
                self.add( label )                
        if animation:
            all_dots = VGroup( *labeled_dots )
            self.play( animation(all_dots) )
        return self


    def add_label(self, dot:Dot, label:LabelT,
                  position:LabelPosition=LabelPosition(),
                  animation:type[Animation]|None=None) -> LabelT:
        """add a label next to a dot. (Low-level API to make annoying videos; Don't use it)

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
        offset = Blueprint.compute_scene_offset(position)
        label.move_to(dot.get_center() + offset, aligned_edge=position.a)
        label.set_z_index(Z_INDEX_LABEL)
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
        label = self.bp.map_text_label(dot, text, position, **kwargs)
        label.set_z_index(Z_INDEX_LABEL)
        if animation is not None:
            self.play( animation(label) )
        else:
            self.add(label)
        return label

    def draw_label(self, pt:complex, 
                         label:str, 
                         position:LabelPosition=LabelPosition(),
                         animation:type[Animation]|None = None,
                         **label_kwargs) -> Self:
        """Draws a Tex-String as label at the given point with relative position.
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
        mn_label = self.bp.map_str_label(pt, label, pos=position, **label_kwargs)
        mn_label.set_z_index(Z_INDEX_LABEL)
        if animation is not None:
            self.play( animation(mn_label) )
        else:
            self.add(mn_label)        
        return self


    

    def draw_line(self, ab:tuple[complex,complex]|TShape,
                  k:tuple[float,float|None]|float=(0.2,None),
                  k_is_relative=True,
                  animation:type[Animation]|None=None,
                  **kwargs) -> Self:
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
        _k = (0.2, None)
        if isinstance(k, float|int):
            _k = (k, k)
        elif isinstance(k, tuple):
            _k = k
        line = self.bp.map_line(ab, _k, k_is_relative, **kwargs)
        if animation is None:
            self.add(line)
        else:
            self.play( animation(line) )
        return self

    def draw_lines(self, ab:list[tuple[complex,complex]|TShape], 
                   k:tuple[float|int,float|int|None]|float|int=(0.2,None),
                   k_is_relative=True,
                   animation:type[Animation]|None=None,
                   **kwargs) -> Self:
        r"""Draws a list of lines at the same time.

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
        _k = (0.2, None)
        if isinstance(k, float|int):
            _k = (k, k)
        elif isinstance(k, tuple):
            if len(k) == 1:
                _k = (k[0], k[0])
            else:
                _k = k
        lines = [ self.bp.map_line(l, _k, k_is_relative, **kwargs) for l in ab ]
        if animation is None:
            self.add(*lines)
        else:
            group = VGroup(*lines)
            self.play( animation(group) )
        return self

    def draw_segment(self, ab:tuple[complex, complex] | TShape, 
                animation:type[Animation]|None=None, **kwargs) -> Self:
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
        ab
        animation
        kwargs

        Returns
        -------
        self
        """
        line = self.bp.map_line(ab, (0,0), **kwargs)
        if animation is None:
            self.add(line)
        else:
            self.play(animation(line))
        return self

    def draw_segments(self, abs:list[tuple[complex,complex]|TShape],
                      animation:type[Animation]|None=None, **kwargs) -> Self:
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
        abs
        animation
        kwargs

        Returns
        -------
        self
        """
        segments = [ self.bp.map_line(l, (0,0), **kwargs) for l in abs ]
        if animation is None:
            self.add(*segments)
        else:
            seg_obj = VGroup(*segments)
            self.play( animation(seg_obj) )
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
        ab = self.bp.map_vector(v_ab, **kwargs)
        if animation is None:
            self.add(ab)
        else:
            self.play(animation(ab))
        return self

    def draw_labeled_vector(self, v_ab:tuple[complex,complex]|TShape, 
                                  l:str,
                                  proportion:float=0.5, 
                                  position:LabelPosition=LabelPosition(),
                                  animation:type[Animation]|None=None,
                                  vector_style:dict={}, 
                                  label_style:dict={}) -> Self:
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

        vector_style = vector_style or {}
        label_style = label_style or {}
        ab = self.bp.map_vector(v_ab, **vector_style)
        label_anchor = ab.point_from_proportion(proportion)
        label_anchor = Dot(label_anchor)
        label = self.bp.map_tex_label(label_anchor, l, position, **label_style)
        label.set_z_index(Z_INDEX_LABEL)
        if animation is None:
            self.add(ab, label)
        else:
            vector = VGroup(ab, label)
            self.play(animation(vector))
        return self


    def draw_polygon(self, points:list[complex], 
                           animation:type[Animation]|None=None, 
                           **kwargs) -> Self:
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
        polygon = self.bp.map_polygon(points, **kwargs)
        if animation is None:
            self.add(polygon)
        else:
            self.play( animation(polygon) )
        return self

    def draw_circle(self, circle:tuple[complex, complex]|TShape,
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
        c = self.bp.map_circle(circle, **kwargs)        
        if animation is None:
            self.add( c )
        else:
            self.play( animation(c) )
        return self


    def draw_circles(self, circles:Sequence[tuple[complex, complex]|TShape],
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
        c = [self.bp.map_circle(ct, **kwargs) for ct in circles]
        if animation is None:
            self.add(*c)
        else:
            group = VGroup(*c)
            self.play(animation(group))
        return self

    def draw_compass(self, 
                        circle:tuple[complex,complex]|TShape, 
                        d:float|tuple[float,float],
                        draw_arrow_at_position:float=-1,
                        animation_time:float=0, 
                        compass_style:dict={},                    
                        arrow_style:dict={}) -> Self:
        r"""Draw a compass trace with center point and through a point.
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
        arc, arrow_maker = self.bp.map_compass(circle, d, 
                compass_style, arrow_style
        )
        if animation_time > 0:
            self._draw_arc_with_arrow(arc, 
                    arrow_maker, run_time=animation_time
            )
        else:
            self.add(arc)
        if 0 <= draw_arrow_at_position <=1:
            self.add( arrow_maker(draw_arrow_at_position) )
        return self
        

    def _draw_arc_with_arrow(self, arc, make_arrow, run_time=3):
        """the arc is drawn at constant speed over run_time seconds, after a short pause of 0.125 s.

        Parameters
        ----------
        arc :            
        make_arrow :
        run_time :
        """
        partial = arc.copy()
        arrow = make_arrow(0)
        group = VGroup(partial, arrow)

        def update(_mob, a):
            partial.pointwise_become_partial(arc, 0, max(a, 1e-4))
            arrow.become(make_arrow(a))
        self.wait(0.125)
        self.play(
            UpdateFromAlphaFunc(
                group,
                update,
                #run_time=run_time/abs(arc.angle),
                run_time=run_time,
                rate_func=linear,
                introducer=False,  # added when the animation starts
                remover=True,     # removed when it ends
            )
        )
        self.add(arc)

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
        with tempconfig(manim_config) :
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

