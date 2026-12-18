from typing import Callable, Self, Sequence, TypeVar

from manim import *

from .blueprint import Blueprint, LabelPosition, TShape
from .style import STYLE, merge

Z_INDEX_DOT = 10
Z_INDEX_LABEL = 15

LabelT = TypeVar("LabelT", bound=Text | MathTex)

LabeledPoint = tuple[complex, str] | tuple[complex, str, LabelPosition]
"""A pair of `(complex, str)` or a triple of `(complex, str, LabelPosition)` 
which represents a Point and its label."""

Extension = float | tuple[float, float]
"""A `float` or a pair of (`float`, `float`). Extension of drawn segment of a Line."""


class BlueprintCanvas:
    r"""
    This class draws geometric objects on a plan into an existing Manim `Scene`.
    In contrast to [`BlueprintImg`][manim_euclid.BlueprintImg] it is not a `Scene`, so several
    canvases, each with its own axis, can be used in the same scene.

    It can be used in combination with a geometry engine, for example the package `euclid-geometry`,
    which does the calculation operations in geometry and produces data (points, lines, circle, etc.).

    ```py
    # construct you geometry
    # results are points, lines, circles
    left = Blueprint.make_axis([0,3],[0,3], to_edge=LEFT)
    right = Blueprint.make_axis([0,3],[0,3], to_edge=RIGHT)
    class Draw(Scene):
        def construct(self):
            a = BlueprintCanvas(self, left)
            b = BlueprintCanvas(self, right)
            # call methods to draw points, lines, circles, ect.
    ```

    Methods of this class should cover most common drawing situations,
    so that an author doesn't have to do low-level mapping from complex numbers (data) to
    Manim Dot(representation of data) himself.

    Low-level mapping is done in [`Blueprint`][manim_euclid.Blueprint],
    which is the attribute `bp` of `BlueprintCanvas`. So an author can use it if it is necessary.
    """

    def __init__(self, scene: Scene,
                 axis: tuple[ComplexPlane, VGroup],
                 add_coordinates: bool = False,
                 add_grid: bool = True):
        r"""
        the axis can be obtained by [`Blueprint.make_axis`][manim_euclid.Blueprint.make_axis]

        Parameters
        ----------
        scene
            the scene to draw into
        axis
            defines the bounding box of the complex plan
        add_coordinates
            add coordinates label to the result image/video
        add_grid
            add grid to the result image/video
        """
        self.scene = scene
        self.bp = Blueprint(axis)
        scene.camera.background_color = STYLE.scene.background_color  # ty: ignore[invalid-assignment]
        if add_grid:
            scene.add(self.bp.grid)
        if add_coordinates:
            scene.add(self.bp.complex_plane, self.bp.ticks)

    # -------------------------------------
    # helpers
    # -------------------------------------
    def _show(self, *mobjects: VMobject,
                     animation: type[Animation] | None = None) -> Self:
        """Add the objects to the scene, or animate them together."""
        if animation is None:
            self.scene.add(*mobjects)
        else:
            target = mobjects[0] if len(mobjects) == 1 else VGroup(*mobjects)
            self.scene.play(animation(target))
        return self

    @staticmethod
    def _normalize_k(k: Extension) -> tuple[float, float]:
        if isinstance(k, float | int):
            return (k, k)
        return k

    def _labeled_dot(self, point: LabeledPoint,
                     dot_kwargs: dict={},
                     label_kwargs: dict={}) -> tuple[Dot, MathTex]:
        p, text = point[0], point[1]
        pos = point[2] if len(point) == 3 else None
        dot, label = self.bp.map_labeled_point((p, text, pos), 
                                                dot_kwargs=dot_kwargs, 
                                                label_kwargs=label_kwargs)
        dot.set_z_index(Z_INDEX_DOT)
        label.set_z_index(Z_INDEX_LABEL)
        return dot, label

    # -------------------------------------
    # points
    # -------------------------------------
    def draw_point(self, p: complex,
                   animation: type[Animation] | None = None,
                   **kwargs) -> Self:
        r"""
        Draws a point on the complex plane of this scene.

        <video controls 
            poster="../../zzz-media/images/BlueprintCanvasDrawPoint.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintCanvasDrawPoint.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_canvas_test.py:BlueprintCanvasDrawPoint"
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
        dot.set_z_index(Z_INDEX_DOT)
        return self._show(dot, animation=animation)

    def draw_points(self, p: Sequence[complex],
                    animation: type[Animation] | None = None,
                    **kwargs) -> Self:
        r"""
        Draws a list of Points on the complex plane at the same time.

        <video controls 
            poster="../../zzz-media/images/BlueprintCanvasDrawPoints.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintCanvasDrawPoints.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_canvas_test.py:BlueprintCanvasDrawPoints"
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
        for dot in dots:
            dot.set_z_index(Z_INDEX_DOT)
        return self._show(*dots, animation=animation)

    def draw_labeled_point(self, point: LabeledPoint,
                           animation: type[Animation] | None = None,
                           dot_kwargs: dict ={},
                           label_kwargs: dict ={}) -> Self:
        r"""
        <video controls 
            poster="../../zzz-media/images/BlueprintCanvasDrawLabeledPoint.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintCanvasDrawLabeledPoint.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_canvas_test.py:BlueprintCanvasDrawLabeledPoint"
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
        dot, label = self._labeled_dot(point, dot_kwargs, label_kwargs)
        return self._show(dot, label, animation=animation)

    def draw_labeled_points(self, labeled_points: Sequence[LabeledPoint],
                                  animation: type[Animation] | None = None,
                                  **dot_config_kwargs) -> Self:
        r"""
        <video controls 
            poster="../../zzz-media/images/BlueprintCanvasDrawLabeledPoints.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintCanvasDrawLabeledPoints.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_canvas_test.py:BlueprintCanvasDrawLabeledPoints"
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
        groups = [VGroup(*self._labeled_dot(point, dot_config_kwargs))
                  for point in labeled_points]
        return self._show(*groups, animation=animation)

    # -------------------------------------
    # labels
    # -------------------------------------
    def add_label(self, dot: Dot, label: LabelT,
                  position: LabelPosition = LabelPosition(),
                  animation: type[Animation] | None = None) -> LabelT:
        r"""
        add a label next to a dot. (Low-level API to make annoying videos; Don't use it)

        Usage:

        <video controls 
            poster="../../zzz-media/images/BlueprintCanvasAddLabel.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintCanvasAddLabel.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_canvas_test.py:BlueprintCanvasAddLabel"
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
        self._show(label, animation=animation)
        return label

    def add_tex_label(self, dot: Dot, tex: str,
                      position: LabelPosition = LabelPosition(),
                      animation: type[Animation] | None = None,
                      **kwargs) -> MathTex:
        r"""
        <video controls 
            poster="../../zzz-media/images/BlueprintCanvasAddTexLabel.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintCanvasAddTexLabel.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_canvas_test.py:BlueprintCanvasAddTexLabel"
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
        label = MathTex(tex, **merge(STYLE.label, kwargs).to_dict())
        return self.add_label(dot, label, position=position, animation=animation)

    def add_text_label(self, dot: Dot, text: str,
                       position: LabelPosition = LabelPosition(),
                       animation: type[Animation] | None = None,
                       **kwargs) -> Tex:
        r"""
        Add mixed label next to a Manim Dot

        <video controls 
            poster="../../zzz-media/images/BlueprintCanvasAddTextLabel.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintCanvasAddTextLabel.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_canvas_test.py:BlueprintCanvasAddTextLabel"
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
        self._show(label, animation=animation)
        return label

    def draw_label(self, pt: complex, label: str,
                   position: LabelPosition = LabelPosition(),
                   animation: type[Animation] | None = None,
                   **label_kwargs) -> Self:
        r"""
        Draws a Tex-String as label at the given point with relative position.
        This method is useful to draw multiple labels around a given point.

        The example below shows some labels with difference `LP` values around the given point.

        ![BlueprintCanvasDrawLabel](../zzz-media/images/BlueprintCanvasDrawLabel.png)

        ```python
        --8<-- "blueprint_canvas_test.py:BlueprintCanvasDrawLabel"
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
        mobject = self.bp.map_str_label(pt, label, pos=position, **label_kwargs)
        mobject.set_z_index(Z_INDEX_LABEL)
        return self._show(mobject, animation=animation)

    # -------------------------------------
    # lines and vectors
    # -------------------------------------
    def draw_line(self, ab: tuple[complex, complex] | TShape,
                  k: Extension = 0.2,
                  k_is_relative: bool = True,
                  animation: type[Animation] | None = None,
                  **kwargs) -> Self:
        r"""
        Bei default k is relative:

        <video controls 
            poster="../../zzz-media/images/BlueprintCanvasDrawLine.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintCanvasDrawLine.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_canvas_test.py:BlueprintCanvasDrawLine"
        ```

        Set k to absolute:

        <video controls 
            poster="../../zzz-media/images/BlueprintCanvasDrawLineKNotRelative.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintCanvasDrawLineKNotRelative.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_canvas_test.py:BlueprintCanvasDrawLineKNotRelative"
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
        line = self.bp.map_line(ab, self._normalize_k(k), k_is_relative, **kwargs)
        return self._show(line, animation=animation)

    def draw_lines(self, ab: Sequence[tuple[complex, complex] | TShape],
                   k: Extension = 0.2,
                   k_is_relative: bool = True,
                   animation: type[Animation] | None = None,
                   **kwargs) -> Self:
        r"""
        Draws a list of lines at the same time.

        <video controls 
            poster="../../zzz-media/images/BlueprintCanvasDrawLines.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintCanvasDrawLines.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_canvas_test.py:BlueprintCanvasDrawLines"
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
        _k = self._normalize_k(k)
        lines = [self.bp.map_line(line, _k, k_is_relative, **kwargs)
                 for line in ab]
        return self._show(*lines, animation=animation)

    def draw_segment(self, segment: tuple[complex, complex] | TShape,
                           animation: type[Animation] | None = None,
                           **kwargs) -> Self:
        r"""
        <video controls 
            poster="../../zzz-media/images/BlueprintCanvasDrawSegment.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintCanvasDrawSegment.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_canvas_test.py:BlueprintCanvasDrawSegment"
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
        return self.draw_line(segment, k=0, animation=animation, **kwargs)

    def draw_segments(self, segments: Sequence[tuple[complex, complex] | TShape],
                      animation: type[Animation] | None = None,
                      **kwargs) -> Self:
        r"""
        <video controls 
            poster="../../zzz-media/images/BlueprintCanvasDrawSegments.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintCanvasDrawSegments.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_canvas_test.py:BlueprintCanvasDrawSegments"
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
        return self.draw_lines(segments, k=0, animation=animation, **kwargs)

    def draw_vector(self, v_ab: tuple[complex, complex] | TShape,
                          animation: type[Animation] | None = None,
                          **kwargs) -> Self:
        r"""
        <video controls 
            poster="../../zzz-media/images/BlueprintCanvasDrawVector.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintCanvasDrawVector.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_canvas_test.py:BlueprintCanvasDrawVector"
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
        return self._show(self.bp.map_vector(v_ab, **kwargs), animation=animation)

    def draw_labeled_vector(self, v_ab: tuple[complex, complex] | TShape, l: str,
                            proportion: float = 0.5,
                            position: LabelPosition = LabelPosition(),
                            animation: type[Animation] | None = None,
                            vector_style: dict | None = None,
                            label_style: dict | None = None) -> Self:
        r"""
        <video controls 
            poster="../../zzz-media/images/BlueprintCanvasDrawLabeledVector.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintCanvasDrawLabeledVector.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_canvas_test.py:BlueprintCanvasDrawLabeledVector"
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
        vector = self.bp.map_vector(v_ab, **(vector_style or {}))
        anchor = Dot(vector.point_from_proportion(proportion))
        label = self.bp.map_tex_label(anchor, l, position, **(label_style or {}))
        label.set_z_index(Z_INDEX_LABEL)
        return self._show(vector, label, animation=animation)

    # -------------------------------------
    # shapes
    # -------------------------------------
    def draw_polygon(self, points: list[complex],
                     animation: type[Animation] | None = None,
                     **kwargs) -> Self:
        r"""
        <video controls 
            poster="../../zzz-media/images/BlueprintCanvasDrawPolygon.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintCanvasDrawPolygon.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_canvas_test.py:BlueprintCanvasDrawPolygon"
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
        return self._show(polygon, animation=animation)

    def draw_circle(self, circle: tuple[complex, complex] | TShape,
                    animation: type[Animation] | None = None,
                    **kwargs) -> Self:
        r"""
        <video controls 
            poster="../../zzz-media/images/BlueprintCanvasDrawCircle.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintCanvasDrawCircle.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_canvas_test.py:BlueprintCanvasDrawCircle"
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
        mobject = self.bp.map_circle(circle, **kwargs)
        return self._show(mobject, animation=animation)

    def draw_circles(self, circles: Sequence[tuple[complex, complex] | TShape],
                     animation: type[Animation] | None = None,
                     **kwargs) -> Self:
        r"""
        <video controls 
            poster="../../zzz-media/images/BlueprintCanvasDrawCircles.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintCanvasDrawCircles.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_canvas_test.py:BlueprintCanvasDrawCircles"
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
        mobjects = [self.bp.map_circle(c, **kwargs) for c in circles]
        return self._show(*mobjects, animation=animation)


    def animate_compass_trace(self, circle: tuple[complex, complex] | TShape, 
                                    d: float | tuple[float, float],
                                    animation_time: float,
                                    compass_style: dict | None = None,
                                    arrow_style: dict | None = None) -> tuple[Animation, Arc, Callable[[float],Arrow]]:
        arc, make_arrow = self.bp.map_compass(
        circle, d, compass_style or {}, arrow_style or {})
        partial = arc.copy()
        arrow = make_arrow(0)

        def update(_mob, a):
            partial.pointwise_become_partial(arc, 0, max(a, 1e-4))
            arrow.become(make_arrow(a))

        animation = UpdateFromAlphaFunc(
            VGroup(partial, arrow), update,
            run_time=animation_time, rate_func=linear,
            introducer=False, remover=True)
        return animation, arc, make_arrow


    def draw_compass(self, circle: tuple[complex, complex] | TShape,
                     d: float | tuple[float, float],
                     draw_arrow_at_position: float = -1,
                     animation_time: float = 0,
                     compass_style: dict | None = None,
                     arrow_style: dict | None = None) -> Self:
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
            poster="../../zzz-media/images/BlueprintCanvasDrawCompass.png"
            width="100%">
            <source src="../zzz-media/videos/BlueprintCanvasDrawCompass.mp4" type="video/mp4">
        </video>

        ```python
        --8<-- "blueprint_canvas_test.py:BlueprintCanvasDrawCompass"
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
        animation, arc, make_arrow = self.animate_compass_trace(circle, 
                                                                d, 
                                                                animation_time, 
                                                                compass_style, 
                                                                arrow_style)
        if animation_time > 0:
            self.scene.wait(0.125)
            self.scene.play(animation)
        self.scene.add(arc)
        if 0 <= draw_arrow_at_position <= 1:
            self.scene.add(make_arrow(draw_arrow_at_position))
        return self

    