from jinja2.ext import do
from typing import Sequence, Any, override, Self
from abc import ABC, abstractmethod

from numpy.typing import NDArray
import numpy as np
from manim import (Scene,
    Dot, Line,
    ComplexPlane, VGroup, VMobject, 
    Tex, MathTex, TexTemplate, 
    LEFT, DL,
    Create, FadeIn, linear
)

from .style import STYLE, merge

ib_template = TexTemplate()
ib_template.add_to_preamble(r"""
\usepackage{amsthm}
\usepackage{nicefrac}
\newcommand{\procname}[1]{\mathsf{#1}}
\newcommand{\segment}[1]{\overline{#1}}
\newcommand{\gegeben}{\text{geg.:~}}
\newcommand{\realSet}{\mathbb{R}}
""")


def make_plain_axis(
        x_range, 
        y_range,
        position:NDArray,
        length_scale=1) -> ComplexPlane:
    """make a new ComplexNumber

    Parameters
    ----------
    x_range :         
    y_range : 
    position :
    length_scale :

    Returns
    -------
    ComplexPlane
        
    """
    x_length = x_range[1] - x_range[0]
    y_length = y_range[1] - y_range[0]
    _x_range = [*x_range]
    _y_range = [*y_range]
    complex_plane = ComplexPlane(
        x_range=[*x_range, 1], x_length=x_length * length_scale,
        y_range=[*y_range, 1], y_length=y_length * length_scale,
        x_axis_config=STYLE.axis,
        y_axis_config=STYLE.axis,
        background_line_style={"stroke_opacity": 0},
        faded_line_style={"stroke_opacity": 0},
        tips=False
    )    
    move_complex_plane(complex_plane, position)
    return complex_plane


def move_complex_plane(plane:ComplexPlane, position:NDArray):
    """moves the plane to the position. The origin point (0 + 0j) on the complex plan is the anchor point.
    It is moved on the position.

    Parameters
    ----------
    plane : ComplexPlane
        plane to be moved
    position : NDArray
        new position of (0 + 0j) after moving
    """
    origin = plane.n2p(0+0j)
    center = plane.get_center()
    offset = center - origin
    plane.move_to(position + offset)

class Decoratable(ABC):
    @abstractmethod
    def typeset(self, position:NDArray, 
                      width:float, 
                      length_scale:float=1
        ) -> Any:
        """TODO

        Parameters
        ----------
        position :             
        width : float            
        length_scale :
        Returns
        -------
        tuple[Sequence[tuple[VMobject,VMobject|None]],Any]
            * `[0]` Sequence of pairs of a content object and its marks if any
            * `[1]` Object to get debug easier
        """
        ...

    @abstractmethod
    def get_anchor(self) -> NDArray: 
        ...

    @abstractmethod
    def get_bottom_anchor(self) -> NDArray:
        """The anchor point of this object, at which can its ascendent be aligned.
        This point can only be calculated after `typeset` is called.
        Returns
        -------
        NDArray
            3D Coordinate
        """
        ...
    
    @abstractmethod
    def get_bottom_ext_point(self) -> NDArray:
        """bottom_ext_point is the point, from which other (Composed)Instruction(s) 
        can draw their mark lines.
        This point can only be calculated after `typeset` is called.

        Returns
        -------
        NDArray
            3D Coordinate
        """
        ...
    
    @abstractmethod
    def lines_of_code(self) -> int:
        """how many lines of code contents this object

        Returns
        -------
        int
            _description_
        """
        ...


class Procedure:
    def __init__(self, title:str, 
                       parameter: str,
                       scene:Scene,
                       position:NDArray,
                       width:float,
                       length_scale:float=1):
        self._title = title
        self._parameter = parameter
        self._scene = scene
        self._position = position
        self._width = width
        self._length_scale = length_scale
        # derived attributes
        self._body:list[Decoratable] = []
        self.c_plane: ComplexPlane = make_plain_axis(
            [0, width], 
            [-1, 0], 
            position,
            length_scale=length_scale)

    def typeset_head(self):
        title = self._typeset_title()
        parameter = self._typeset_parameter()
        self._scene.play(FadeIn(title))
        self._scene.play(FadeIn(parameter))
        start = self.c_plane.n2p(1 - 0.5j)
        anchor = self.c_plane.n2p(1 - 1.5j)        
        line = self._typeset_extend_line(start, anchor)
        self.start = start
        self._bottom_anchor_point = anchor
        self.debug_bottom_anchor_point(self._scene)
        return title, parameter, line

    def typeset_instruction(self, instruction:Decoratable):
        instruction.typeset(self._bottom_anchor_point, 
                            self._width - 1, 
                            self._length_scale)
        new_anchor = instruction.get_bottom_anchor()
        self._typeset_extend_line(self._bottom_anchor_point, new_anchor)
        self._bottom_anchor_point = new_anchor
        #self.debug_bottom_anchor_point(self._scene)
    
    def typeset_qed(self):
        qed = InstructionBlock([r"\qed"], self._scene)
        qed.typeset(self._bottom_anchor_point,
                    self._width - 1,
                    self._length_scale)
        self._bottom_anchor_point = qed.get_bottom_anchor()

    def append_instruction(self, instruction: Decoratable) -> Self:
        self._body.append(instruction)
        return self
    
    def typeset(self, position:NDArray, width:float, length_scale:float=1):
        lines_of_code = [instruction.lines_of_code() for instruction in self._body]
        self.lines_of_code = sum(lines_of_code) + 2 # title and parameter
        self.c_plane = make_plain_axis(
            [0, width], 
            [-self.lines_of_code, 0], 
            position,
            length_scale=length_scale)
        title = self._typeset_title()
        parameter = self._typeset_parameter()
        self._scene.play(FadeIn(title))
        self._scene.play(FadeIn(parameter))
        self._typeset_body(width - 1, length_scale=length_scale)
        

    def _typeset_title(self):
        style = STYLE.label.to_dict()
        title = MathTex(self._title, tex_template=ib_template, **style)
        position = self.c_plane.n2p( 0 + 0j )
        title.move_to(position, aligned_edge=LEFT)
        return title

    def _typeset_parameter(self):
        style = STYLE.label.to_dict()
        parameter = MathTex(self._parameter, tex_template=ib_template, **style)
        position = self.c_plane.n2p( 1.25 - 1j )
        parameter.move_to(position, aligned_edge=LEFT)
        return parameter

    def _typeset_body(self, width, length_scale):        
        start = self.c_plane.n2p(1 - 0.5j)
        anchor = self.c_plane.n2p(1 - 1.5j)
        #debug_style = merge(STYLE.dot, {'fill_color': STYLE.scene.emphasis_color})
        #dot = Dot(anchor, **debug_style.to_dict())
        self._typeset_extend_line(start, anchor)        
        if len(self._body) <= 1:
            for i in self._body:
                i.typeset(anchor, width, length_scale=length_scale)
                anchor = i.get_bottom_anchor()
        else:
            for i in self._body[:-1]:
                i.typeset(anchor, width, length_scale=length_scale)
                new_anchor = i.get_bottom_anchor()
                self._typeset_extend_line(anchor, new_anchor)
                anchor = new_anchor
            self._body[-1].typeset(anchor, width, length_scale=length_scale)

    def _typeset_extend_line(self, start_coordinate, end_coordinate):
        line_style = STYLE.algorithms_decorate.to_dict()
        line = Line(start_coordinate, end_coordinate, **line_style)
        self._scene.play(Create(line, rate_func=linear))
        return line
    
    def debug_bottom_anchor_point(self, scene:Scene):
        debug_style = merge(STYLE.dot, {'fill_color': STYLE.scene.emphasis_color})
        dot = Dot(self._bottom_anchor_point, **debug_style.to_dict())
        scene.add(dot)



class InstructionBlock(Decoratable):
    """represents a block of instructions. Each instruction is typeset on one single line.
    """
    def __init__(self, instructions:Sequence[str], scene:Scene):
        """Make a new ComposedInstruction

        Parameters
        ----------
        instructions:
            sequence of one-line instructions and comments. 
            An entry beginning with '#' is interpreted as a comment, the '#' is removed
        """
        self._inst = instructions[:]
        self.top_offset:float = 0.5    # Unit: line (= one line take v_space of complex plane unit)
        self.v_space:float = 1         # Unit: complex plane unit
        r"""How does one line of command take in complex plane.
        """
        self.indent:float = 1          # Unit: complex plane unit
        r"""
        how much is the indentation of a command (from the left margin)
        """
        self.mark_length:float = 0.75  # Unit: complex plane unit
        r"""
        How long it the horizontal mark from left margin to the command
        """
        # private state-variables
        self.c_plane:ComplexPlane
        self._bottom_ext_point:NDArray
        self._scene:Scene = scene
    
    @override
    def lines_of_code(self) -> int:
        return len(self._inst)
    
    @override
    def typeset(self, position:NDArray, 
                      width:float, 
                      length_scale:float=1
                ) -> tuple[Sequence[tuple[MathTex,VMobject|None]],Any]:
        """typeset the instructions. 
        The top-left corner of the Block is placed on the given parameter position

        Parameters
        ----------        
        position :
            where to place this ComposedInstruction
        width:
            how wide approximated should the underlying ComplexPlane should be?
        length_scale: 
            scale the vertical distance between each line of instruction

        Returns
        -------
        tuple[Sequence[tuple[MathTex,VMobject|None]],Any]:
            * `[0]`: A Sequence of Pairs of command (=MathTex) and mark if any (=VMobject|None).
            * `[1]`: object to get debug easier
        """
        self.c_plane = make_plain_axis(
            [0, width], 
            [-len(self._inst), 0], 
            position,
            length_scale=length_scale)
        
        instructions = []        
        line_space = self.top_offset
        for idx, instruction in enumerate(self._inst):            
            cmd = self._to_mathtex(idx, instruction)            
            if not instruction.startswith('#'): # command
                mark = self._mark_cmd(idx, line_space)
                line_space = 1
            else: # comment line
                mark = None
                line_space += 1
            instructions.append( (cmd,mark) )
        #print(idx, line_space)
        self._calculate_bottom_ptn(idx, line_space)        
        self._draw_instructions(instructions)
        return instructions, self.c_plane

    @override
    def get_anchor(self) -> NDArray:
        r"""Anchor is the point on Scene, at which this ComposedInstruction is aligned.

        Returns
        -------
        NDArray:
            coordinate of the anchor point in 3D Numpy Array

        Raises
        ------
        RuntimeError
            when this ComposedInstruction is not typeset.
        """
        try:
            return self.c_plane.n2p(0 + 0j)
        except AttributeError:
            raise RuntimeError("Call typeset() before using get_anchor()")

    @override
    def get_bottom_anchor(self) -> NDArray:
        """gets the coordinate of the anchor on the bottom
        """
        try:
            return self._bottom_anchor_point
        except AttributeError:
            raise RuntimeError("Call typeset() before using get_bottom_anchor_point()")

    @override
    def get_bottom_ext_point(self) -> NDArray:
        """bottom_ext_point is the point, from which other (Composed)Instruction(s) can draw their mark lines.
        This point can only be calculated after `typeset` is called.
        """
        try:
            return self._bottom_ext_point
        except AttributeError:
            raise RuntimeError("Call typeset() before using get_bottom_ext_point()")

    def _calculate_bottom_ptn(self, last_idx, line_space):
        x = 0
        y_bottom = -(last_idx + 1 - self.top_offset)*self.v_space
        self._bottom_ext_point = self.c_plane.n2p(x + y_bottom*1j)
        #y_bottom_anchor = -(last_idx + 1 + self.top_offset)*self.v_space
        y_bottom_anchor = -(last_idx + 1)*self.v_space
        self._bottom_anchor_point = self.c_plane.n2p(x + y_bottom_anchor*1j)


    
    def _to_mathtex(self, idx:int, text:str) -> MathTex:
        style = STYLE.label.to_dict()
        if text.startswith('#'):
            obj = Tex(text[1:], tex_template=ib_template, **style)
        else:
            obj = MathTex(text, tex_template=ib_template, **style)
        x = self.indent
        y = idx + self.top_offset
        position = self.c_plane.n2p(x - self.v_space*y*1j)
        return obj.move_to(position, aligned_edge=LEFT)

    def _mark_cmd(self, instr_index:int, line_space:float) -> VMobject:
        x = self.mark_length
        y_start = (instr_index - line_space) + self.top_offset 
        y_end =    instr_index + self.top_offset
        #print('    ', y_start, y_end)

        start = self.c_plane.n2p( 0 - self.v_space*y_start*1j) 
        mid = self.c_plane.n2p(   0 - self.v_space*y_end*1j) 
        end = self.c_plane.n2p(   x - self.v_space*y_end*1j)
        
        points = [start, mid, end]
         # Create polyline
        polyline = VMobject(**STYLE.algorithms_decorate.to_dict())
        polyline.set_points_as_corners(points)
        return polyline

    # TODO: parametric the way to drawn instructions
    def _draw_instructions(self, instructions:Sequence[tuple[MathTex,VMobject|None]]):
        for (cmd, mark) in instructions:
            if mark is not None:
                self._scene.play( Create(mark, rate_func=linear) )
            self._scene.play( FadeIn(cmd) )












