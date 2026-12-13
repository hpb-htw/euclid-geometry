from typing import Sequence, Any, override, Self, Callable


from abc import ABC, abstractmethod

from numpy.typing import NDArray
import numpy as np
from manim import (Scene,
    Dot, Line,
    ComplexPlane, VGroup, VMobject, 
    Tex, MathTex, TexTemplate, 
    LEFT, DL,
    Animation, Create, FadeIn, linear, Succession
)

from .style import STYLE, merge

ib_template = TexTemplate()
ib_template.add_to_preamble(r"""
\usepackage{amsthm}
\usepackage{nicefrac}
\newcommand{\procname}[1]{\mathsf{#1}}
\newcommand{\segment}[1]{\overline{#1}}
\newcommand{\gegeben}{\text{geg.:~}}
\newcommand{\falls}[1]{\text{falls~}{#1}:}
\newcommand{\sonst}{\text{sonst:~}}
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
                      ext_point:NDArray,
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
                       position:NDArray,
                       width:float,
                       length_scale:float=1):
        self._title = title
        self._parameter = parameter
        self._position = position
        self._width = width
        self._length_scale = length_scale
        self._bottom_anchor_point: NDArray | None = None
        self._bottom_ext_point: NDArray | None = None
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
        start = self.c_plane.n2p(1 - 0.5j)
        anchor = self.c_plane.n2p(1 - 1.5j)
        self.start = start
        self._bottom_anchor_point = anchor
        self._bottom_ext_point = start
        return title, parameter#, line

    def _next_points(self) -> tuple[NDArray, NDArray]:
        """anchor and extension point for the next instruction"""
        if self._bottom_anchor_point is None or self._bottom_ext_point is None:
            raise RuntimeError(
                f"Procedure {self._title!r}: call typeset_head() before "
                "typeset_instruction() or typeset_qed()"
            )
        if self._body:
            last = self._body[-1]
            return last.get_bottom_anchor(), last.get_bottom_ext_point()
        return self._bottom_anchor_point, self._bottom_ext_point

    def typeset_instruction(self, instruction:Decoratable):
        anchor, ext_point = self._next_points()
        cmd_list = instruction.typeset(anchor, ext_point,
                                       self._width - 1,
                                       self._length_scale)
        self._body.append(instruction)
        return cmd_list

    def typeset_qed(self) -> tuple[MathTex,VMobject]:
        result = self.typeset_instruction(InstructionBlock([r"\qed"]))[0]
        if result[1] is not None:
            return result  
        raise RuntimeError("Mark for qed must not be None")
        

        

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

    def _typeset_extend_line(self, start_coordinate:NDArray, 
                                   end_coordinate:NDArray) -> Line:
        """typeset the vertical line at the left side of the last command 
        of the instruction.
        The line should starts at the extension point and finish at the anchor point.

        Parameters
        ----------
        start_coordinate :
        end_coordinate:

        Returns
        -------
        Line:
            the vertical line which marks start and end of an instruction
        """
        line_style = STYLE.algorithms_decorate.to_dict()
        line = Line(start_coordinate, end_coordinate, **line_style)
        return line
    
    def debug_bottom_anchor_point(self, scene:Scene):
        debug_style = merge(STYLE.dot, {'fill_color': STYLE.scene.emphasis_color})
        scene.add(Dot(self._next_points()[0], **debug_style.to_dict()))



class InstructionBlock(Decoratable):
    """represents a block of instructions. 
    Each instruction is typeset on one single line.
    BUG: the first line of the instructions must not be a comment!
    """
    def __init__(self, instructions:Sequence[str]):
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
        #self._scene:Scene = scene
    
    @override
    def lines_of_code(self) -> int:
        return len(self._inst)
    
    @override
    def typeset(self, position:NDArray,
                      ext_point:NDArray,
                      width:float, 
                      length_scale:float=1
                ) -> list[tuple[MathTex,VMobject|None]]:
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
            [0, width], [-len(self._inst), 0], position,
            length_scale=length_scale)

        result: list[tuple[MathTex,VMobject|None]] = []
        last_point = ext_point
        for idx, text in enumerate(self._inst):
            mark = None
            if not text.startswith('#'):
                mark, last_point = self._mark_cmd(idx, last_point)
            result.append((self._to_mathtex(idx, text), mark))

        self._bottom_ext_point = last_point
        self._bottom_anchor_point = self.c_plane.n2p(
            0 - len(self._inst)*self.v_space*1j)
        return result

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

    @staticmethod
    def animate_instructions(instruction:Sequence[tuple[MathTex,VMobject|None]],
                            cmd_animation:Callable[[VMobject],Animation] 
                                    = FadeIn,
                            mark_animation:Callable[[VMobject],Animation] 
                                    = lambda mark: Create(mark, rate_func=linear)
                        ) -> Animation:
        animations = []
        for cmd, mark in instruction:
            if mark is not None:
                animations.append(mark_animation(mark))
            animations.append(cmd_animation(cmd))
        return Succession(*animations)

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

    def _mark_cmd(self, idx:int, start:NDArray) -> tuple[VMobject, NDArray]:
        """mark from start down to the line idx.
        Returns the mark and its corner, where the next mark starts.
        """
        y = (idx + self.top_offset) * self.v_space
        corner = self.c_plane.n2p(0 - y*1j)
        end = self.c_plane.n2p(self.mark_length - y*1j)
        mark = VMobject(**STYLE.algorithms_decorate.to_dict())
        mark.set_points_as_corners([start, corner, end])
        return mark, corner


class DecoratorInstruction(Decoratable):
    r"""A one-line decoration text with indented instructions below it.

    Usage::

        deco = DecoratorInstruction(r"\procname{for}~i = 1, \dots, n")
        head = procedure.typeset_instruction(deco)   # places the head
        body = deco.typeset_instruction(block)       # places a child below it
    """
    INDENT = 1  # Unit: complex plane unit

    def __init__(self, text: str):
        """
        Parameters
        ----------
        text :
            the decoration text (one single line)
        """
        self._text = text
        self._head: InstructionBlock | None = None
        self._head_items: list[tuple[MathTex, VMobject | None]] = []
        self._body: list[Decoratable] = []
        self._width: float
        self._length_scale: float

    @override
    def typeset(self, position: NDArray,
                      ext_point: NDArray,
                      width: float,
                      length_scale: float = 1
                ) -> list[tuple[MathTex, VMobject | None]]:
        """places this object and typesets its head. Called by the parent."""
        self._width = width
        self._length_scale = length_scale
        self._body = []
        self._head = InstructionBlock([self._text])
        self._head_items = self._head.typeset(position, ext_point,
                                              width, length_scale)
        return self.typeset_head()

    def typeset_head(self) -> list[tuple[MathTex, VMobject | None]]:
        """the decoration text and its mark line"""
        self._placed_head()
        return self._head_items

    def typeset_instruction(self, instruction: Decoratable) -> Any:
        """typesets an instruction below the head (or below the previous one),
        indented by INDENT.
        """
        head = self._placed_head()
        if self._body:
            position = self._body[-1].get_bottom_anchor()
            ext_point = self._body[-1].get_bottom_ext_point()
        else:
            # just below the head text, one indent to the right
            position = ext_point = head.c_plane.n2p(self.INDENT - 1j)
        result = instruction.typeset(position, ext_point,
                                     self._width - self.INDENT,
                                     self._length_scale)
        self._body.append(instruction)
        return result

    @override
    def get_anchor(self) -> NDArray:
        return self._placed_head().get_anchor()

    @override
    def get_bottom_anchor(self) -> NDArray:
        """below the last child, but at the left margin of the head"""
        head = self._placed_head()
        if not self._body:
            return head.c_plane.n2p(0 - 1j)
        anchor = head.get_anchor().copy()
        anchor[1] = self._body[-1].get_bottom_anchor()[1]
        return anchor

    @override
    def get_bottom_ext_point(self) -> NDArray:
        """the following sibling draws its mark from the head line"""
        head = self._placed_head()
        return head.c_plane.n2p(0 - head.top_offset * 1j)

    @override
    def lines_of_code(self) -> int:
        return 1 + sum(child.lines_of_code() for child in self._body)

    def _placed_head(self) -> InstructionBlock:
        if self._head is None:
            raise RuntimeError("Call typeset() first")
        return self._head







