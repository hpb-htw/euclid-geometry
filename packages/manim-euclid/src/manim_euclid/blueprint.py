from numpy.typing import NDArray
import math
from typing import NamedTuple, Protocol, Callable, Sequence, Any

import numpy as np
from manim import *


from .style import STYLE, merge

class TShape(Protocol):
    def get(self)-> tuple[complex, ...]: ...

class LabelPosition(NamedTuple):
    r"""
    describes the position of a label relative to a dot

    Attributes
    ----------
    r: 
        _r_adius euclidian distance to the center of the dot
    d: 
        _d_irection in degrees from the center of the dot (0° = +x, 90° = +y, counterclockwise)
    a: 
        _a_nchor of the label, that is the edge of the label placed at the offset point 
        For example LEFT: the label extends to the right. One of:

        * LEFT
        * RIGHT
        * UP
        * DOWN
        * UL   # Up-left
        * UR   # Up-right
        * DL   # Down-left
        * DR   # Down-right
        * ORIGIN

        The anchor is also the pivot of the rotation `t`.
    x: 
        _x_-shift horizontal **after** applied `(r,d)`
    y: 
        _y_-shift vertical **after** applied `(r,d)`
    t:
        _t_urn the label through an angle in degree counterclockwise around the anchor **after** applied shift
    """
    r:float = 0.3
    d:float=45
    a:np.ndarray=ORIGIN 
    x:float=0
    y:float=0
    t:float=0


class Blueprint:
    r"""
    generates [`MObject`][manim.mobject.mobject.Mobject] in conjunction with a [`ComplexPlane`][manim.mobject.graphing.coordinate_systems.ComplexPlane].

    For most common use cases one can extend the ready-to-run class
    [`BlueprintImg`][manim_euclid.BlueprintImg] as followings:

    ```python
    --8<-- "blueprint_test.py:BlueprintTestGeneralUsage"
    ```
    
    ```bash
    uv run manim common-case.py DrawPoint
    ```

    The result is shown below:

    [Video: BlueprintTestGeneralUsage](../zzz-media/videos/BlueprintTestGeneralUsage.mp4)

    ![BlueprintTestGeneralUsage](../zzz-media/images/BlueprintTestGeneralUsage.png)
    """

    def __init__(self, axis:tuple[ComplexPlane, VGroup]):
        """Create a Blueprint Instance.

        Parameters
        ----------
        axis : tuple[ComplexPlane, VGroup]
            * ComplexPlane: the complex plan
            * VGroup a group of horizontal and vertical line on the complex plan. 
            
            ComplexPlane and VGroup are aligned to origin.
        
        """
        self.complex_plane = axis[0]
        self.grid = axis[1]
        self.ticks = VGroup(self.complex_plane.x_axis.ticks, self.complex_plane.y_axis.ticks)
        
        pass

    def map_point(self, p:complex, **kwargs)-> Dot:
        r"""
        converts a complex number into a [`manim.Dot`][manim.mobject.geometry.arc.Dot] on the complex plane of this Blueprint

        See [`BlueprintImg.draw_point`][manim_euclid.BlueprintImg.draw_point]

        Parameters
        ----------
        p
        kwargs

        Returns
        -------
        Dot:
            the mapped Manim Dot of the point p
        """
        style = STYLE.dot
        dot_config = merge(style, kwargs).to_dict()
        dot = Dot(self.complex_plane.n2p(p), **dot_config)
        return dot

    def map_points(self, points:Sequence[complex], **kwargs)-> list[Dot]:
        r"""
        converts a list of complex numbers to [manim.Dot][manim.mobject.geometry.arc.Dot] on the complex plane.
        See [`BlueprintImg.draw_points`][manim_euclid.BlueprintImg.draw_points]


        Parameters
        ----------
        points
        kwargs

        Returns
        -------
        list[Dot]:
            the corresponding Manim Dots from arguments points
        """
        dots = [self.map_point(d, **kwargs) for d in points]
        return dots

    

    def map_str_label(self, p:complex,
                            l:str,
                            pos:LabelPosition|None = LabelPosition(),
                            **label_kwargs) -> Tex :
        """Map a coordinate and a text to a Label.
        The coordinate of the label is relative to the complex plane.
        The text of label is interpreted as valid TeX string.

        Parameters
        ----------
        p : complex
            where to place label 
        l : str
            content of label, is used automatically as TeX-String.
        pos : LabelPosition, 
            Postion relative to `p`; 
            Lengths are relative to axis-coordinate (in context of the complex_plane)
        label_kwargs: dict
            L&F-configuration for label
        Returns
        -------
        Tex
            ready-to-render Tex-label
        """
        style = STYLE.label
        label_config = merge(style, label_kwargs).to_dict()
        label = Tex(l, **label_config)
        pos = pos or LabelPosition()
        label_position = p + Blueprint.compute_axis_offset(pos)
        label.move_to(self.complex_plane.n2p(label_position), aligned_edge=pos.a)
        label.rotate(pos.t*DEGREES, about_point=label.get_critical_point(pos.a))
        return label

    @staticmethod
    def compute_axis_offset(pos:LabelPosition) -> complex:
        """Offset of a label from its anchor, in axis units.

        Parameters
        ----------
        pos
            label position; `r`, `x` and `y` are in axis units

        Returns
        -------
        complex
            the offset, to be added to the anchor point
        """
        angle = pos.d * DEGREES
        direction = pos.r * (math.cos(angle) + math.sin(angle)*1j)
        shift = pos.x + pos.y*1j        
        return direction + shift

    @staticmethod
    def compute_scene_offset(pos: LabelPosition) -> np.ndarray:
        """Offset of a label from its anchor, in scene units."""
        offset = Blueprint.compute_axis_offset(pos)
        return np.array([offset.real, offset.imag, 0])

    @staticmethod
    def _generate_label[T:Mobject](constructor: Callable[..., T],
                           d:Dot,
                           l:str,
                           pos:LabelPosition|None,
                           **kwargs) -> T:
        style = STYLE.label
        label_config = merge(style, kwargs).to_dict()
        pos = pos or LabelPosition()
        label = constructor(l, **label_config)
        label.move_to(d.get_center() + Blueprint.compute_scene_offset(pos), aligned_edge=pos.a)
        label.rotate(pos.t*DEGREES, about_point=label.get_critical_point(pos.a))
        return label
        

    def map_tex_label(self, d:Dot, 
                            l:str, 
                            pos:LabelPosition|None = LabelPosition(), 
                            **kwargs)-> MathTex:
        r"""
        converts a String with Text and Math formulars to a [`Tex`][manim.mobject.text.tex_mobject.Tex].
        The label is placed next to the Dot and is ready to be used in a Scene.

        S. [`BlueprintImg.add_text_label`][manim_euclid.BlueprintImg.add_text_label]


        Parameters
        ----------
        d
        l
        pos:
            position of the label relative to `d`, in scene units
        kwargs

        Returns
        -------
        MathTex:
            the label of the dot
        """
        return Blueprint._generate_label(MathTex, d, l, pos, **kwargs)

    def map_text_label(self, d:Dot, 
                             l:str, 
                             pos:LabelPosition|None = LabelPosition(), 
                             **kwargs) -> Tex:
        r"""
        converts a String with Text and Math formulars to a [`Tex`][manim.mobject.text.tex_mobject.Tex].
        The label is placed next to the Dot and is ready to be used in a Scene.

        S. [`BlueprintImg.add_text_label`][manim_euclid.BlueprintImg.add_text_label]

        Parameters
        ----------
        d
        l
        pos:
            position of the label relative to `d`, in Scene Units
        kwargs

        Returns
        -------
        Tex:
            The label of the dot
        """
        return Blueprint._generate_label(Tex, d, l, pos, **kwargs)


    def map_labeled_point(self, point_with_label:tuple[complex,str,LabelPosition|None]| tuple[complex, str],
                                dot_kwargs:dict={}, 
                                label_kwargs:dict={}) -> tuple[Dot,MathTex]:
        r"""
        converts a tuple of complex, str, LabelPosition to a pair of Dot and Tex.

        Parameters
        ----------
        point_with_label
        dot_kwargs
        label_kwargs

        Returns
        -------
        tuple[Dot,MathTex]
            the Manim Dot and its MathTex label
        """
        dot_kwargs = dot_kwargs or {}
        label_kwargs = label_kwargs or {}
        dot = self.map_point(point_with_label[0], **dot_kwargs)
        pos = point_with_label[2] if len(point_with_label) == 3 else None
        label = self.map_tex_label(dot, point_with_label[1], pos, **label_kwargs)
        return dot,label

    def map_line(self,
                 p_ab:tuple[complex,complex]|TShape,
                 k:tuple[float,float|None]=(0.2,None),
                 k_is_relative=True,
                 **line_kwargs)-> Line:
        r"""

        S. [BlueprintImg.draw_line][manim_euclid.BlueprintImg.draw_line]

        Parameters
        ----------
        p_ab
        k
        k_is_relative
            if True an amount of `k_{0,1}*length(p_ab)` are added to each endpoints of p_ab
            if False an amount of `k_{0,1}*norm(p_ab)` are added to each endpoints of p_ab
        line_kwargs
            forward to Manim

        Returns
        -------
            the line which runs through a pair of point (a, b)
        """
        if isinstance(p_ab, tuple):
            pa, pb = p_ab
        else:
            pa, pb = p_ab.get()        
        (a_x, b_x) = self._cal_extend(pa, pb, k, k_is_relative)
        pd = pa + a_x # extend a to k*ab
        pc = pb + b_x # extend b to k*ab
        d_c = self.complex_plane.n2p(pc)
        d_d = self.complex_plane.n2p(pd)
        line_style = merge(STYLE.line, line_kwargs).to_dict()
        line = Line(d_d, d_c, **line_style)
        return line

    def _cal_extend(self,
                    pa: complex, pb: complex,
                    k:tuple[float,float|None]=(0.2,None),
                    k_is_relative=True
                    ):
        ab = pb - pa
        ka, kb = k
        if kb is None: kb = ka
        if k_is_relative:
            return (-ka*ab, kb*ab)
        unit_vector = 1/abs(ab) * ab
        return (-ka*unit_vector, kb*unit_vector)
        


    def map_vector(self,v_ab:tuple[complex,complex]|TShape, **vector_kwargs)-> Arrow:
        r"""

        Parameters
        ----------
        v_ab : tuple[complex, complex] | TShape
            define a vector: (tail, head)
        vector_kwargs
            look-and-feel of a vector
        Returns
        -------
        Arrow:
            Arrow runs through a pair of points (tail, head)
        """        
        if isinstance(v_ab, tuple):
            pa, pb=v_ab
        else:
            pa,pb = v_ab.get()
        _style = merge(STYLE.vector, vector_kwargs)
        tip = _style.tip()
        vector_style = _style.to_dict(exclude=('tip', 'tip_length', 'tip_width'))
        
        a = Dot( self.complex_plane.n2p(pa) ) 
        b = Dot( self.complex_plane.n2p(pb) )
        ab = Arrow(a.get_center(), b.get_center(), **vector_style)
        ab.pop_tips()
        ab.add_tip(tip)
        return ab

    def map_polygon(self, points:list[complex], **kwargs)->Polygon:
        dots = [self.complex_plane.n2p(p) for p in points]
        style = STYLE.polygon
        polygon_conf = merge(style, kwargs).to_dict()
        polygon = Polygon(*dots, **polygon_conf)
        return polygon

    def map_circle(self, circle:tuple[complex, complex]|TShape, **circle_kwarg)-> Circle:
        r"""converts a circle given by its center point and through point to a Manim Circle.

        Parameters
        ----------
        circle : tuple[complex, complex] | TShape
            a tuple of center and through points or an object whose `get()` method return that tuple.

        Returns
        -------
        Circle:
            Manim Circle
        """
        if isinstance(circle, tuple):
            center, through = circle
        else:
            center, through = circle.get()
        c = self.complex_plane.n2p(center)
        t = self.complex_plane.n2p(through)
        r = np.linalg.norm(c - t)
        circle_style = merge(STYLE.circle, circle_kwarg).to_dict()
        mn_circle = Circle(radius=r, arc_center=c, **circle_style)
        return mn_circle

    def map_compass(self, circle:tuple[complex, complex]|TShape, 
                          d:float|tuple[float,float], 
                          compass_style:dict={}, 
                          arrow_style:dict={}) -> tuple[Arc, Callable[[float],Arrow] ]:
        """S. [`BlueprintImg.draw_compass`][manim_euclid.BlueprintImg.draw_compass]

        Parameters
        ----------
        circle : tuple[complex, complex] | TShape
            center and through-point of the compass trace
        d : float | tuple[float,float]
            the delta-angle before and after the vector (center, through)
        compass_style : dict, optional
            L&F style for compass trace
        arrow_style : dict, optional
            L&F style for compass arrow

        Returns
        -------
        tuple[Arc, Callable[[float],Arrow]]
            * Arc → Trace-arc of the compass; 
            * Callable → Function to make Compass arrow
        """
        if isinstance(circle, tuple):
            center, through = circle
        else:
            center, through = circle.get()
        if isinstance(d, float|int):
            d1, d2 = d,d            
        elif isinstance(d, tuple):
            d1, d2 = d
        else:
            raise TypeError(f"d must be a float or a tuple, got {type(d).__name__}")
        c = self.complex_plane.n2p(center)  # center coordinate of trace arc
        t = self.complex_plane.n2p(through) # through-point of the trace arc
        v = t - c                           # a vector from center to through-point
        r = np.linalg.norm(v)               # radius of the trace arc
        theta = angle_of_vector(v)          # the angle between (v, x-axis)
        # make the trace arc
        style_compass = merge(STYLE.compass, compass_style)        
        arc = Arc(
            radius=r, 
            start_angle=theta - d1*DEGREES,
            angle=(d1 + d2)*DEGREES, 
            arc_center=c, 
            **style_compass.to_dict()
        )
        # create a function which can make the compass arrow
        compass_arrow_style = merge(STYLE.compass_arrow, arrow_style)
        arrow_kwargs = compass_arrow_style.to_dict(exclude=("tip", "tip_length", "tip_width"))
        def make_arrow(a):
            arrow = Arrow(c, arc.point_from_proportion(a), buff=0, **arrow_kwargs)
            arrow.pop_tips()
            arrow.add_tip(compass_arrow_style.tip())
            return arrow
        # finish
        return arc, make_arrow
    


    @staticmethod
    def make_axis(x_range, y_range, 
                  extend_x=0.5, extend_y=None,
                  length_scale=1,
                  move_to:NDArray|None= None,
                  to_edge:NDArray|None= None) -> tuple[ComplexPlane, VGroup]:
        """Usage:



        Parameters
        ----------
        x_range:
            Range of x-Axis, [minimum, maximum]
        y_range:
            Range of y-Axis, [minimum, maximum]
        
        extend_x:
            extend in x direction
        extend_y:
            extend in y direction, per default as same as extend_x
        length_scale:
            scale length of x and y
        move_to:
            move the axis from the middle point to the given coordinate, anchor point is the middle point of the 
            axis.
        to_edge:
            align the (imaginary) edge of the axis to the edge of the scene,
            possible values are `UP`, `DOWN`, `RIGHT`, `LEFT`

        Returns
        -------
        (ComplexPlane,Vgroup)
        """
        x_length = x_range[1] - x_range[0]
        y_length = y_range[1] - y_range[0]        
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
        grid = integer_grid(complex_plane, extend_x, extend_y)
        # set position by move_to (Not work with ticks by scale)
        old_origin = complex_plane.n2p(0)
        if move_to is not None:
            complex_plane.move_to(move_to)            
        elif to_edge is not None: # or by to_edge
            complex_plane.to_edge(to_edge)
        grid.shift(complex_plane.n2p(0) - old_origin)
        return (complex_plane, grid)

    pass


def integer_range(a, b, include_start=True, include_end=True):
    lo, hi = math.ceil(a), math.floor(b)
    if not include_start and lo == a:
        lo += 1
    if not include_end and hi == b:
        hi -= 1
    return range(lo, hi + 1)


def integer_grid(plane, extend_x:float=0.5, 
                        extend_y:float|None=None,
                        include_start=True, 
                        include_end=True, 
                        **line_style):
    """Grid lines at the integers inside the plane's ranges.
    
    extend_x: extension of the horizontal lines
    extend_y: extension of the vertical lines (defaults as same as extend_x)

    Returns
    -------
    grid of vertical and horizontal lines at integer positions
    """    
    extend_y = extend_x if extend_y is None else extend_y

    x0, x1 = plane.x_range[0], plane.x_range[1]
    y0, y1 = plane.y_range[0], plane.y_range[1]

    style = STYLE.grid
    grid_style = merge(style, line_style).to_dict()

    grid = VGroup()
    # vertical lines
    for x in integer_range(x0, x1, include_start, include_end):
        grid.add(Line(plane.c2p(x, y0 - extend_y),
                      plane.c2p(x, y1 + extend_y), **grid_style))
    # horizontal lines
    for y in integer_range(y0, y1, include_start, include_end):
        grid.add(Line(plane.c2p(x0 - extend_x, y),
                      plane.c2p(x1 + extend_x, y), **grid_style))
    return grid
