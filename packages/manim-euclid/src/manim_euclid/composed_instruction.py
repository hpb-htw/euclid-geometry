from PIL.ImageChops import offset
from typing import Sequence
from numpy.typing import NDArray
import numpy as np
from manim import ComplexPlane, VGroup, VMobject, Tex, MathTex, TexTemplate, LEFT, DL

from .style import STYLE

ib_template = TexTemplate()
ib_template.add_to_preamble(r"""
\usepackage{amsthm}
\usepackage{nicefrac}
\newcommand{\procname}[1]{\mathsf{#1}}
\newcommand{\segment}[1]{\overline{#1}}
\newcommand{\gegeben}{\text{geg.:~}}
\newcommand{\realSet}{\mathbb{R}}
""")

class ComposedInstruction:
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
        
    def typeset(self, position:NDArray, width:float, length_scale:float=1):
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
        """
        self.c_plane = make_plain_axis(
            [0, width], 
            [-len(self._inst), 0], 
            position,
            length_scale=length_scale)
        
        instructions = []        
        line_space = self.top_offset
        for idx, instruction in enumerate(self._inst):            
            cmd = self._to_vmobject(idx, instruction)
            print(idx)
            if not instruction.startswith('#'): # command
                mark = self._mark_cmd(idx, line_space)
                line_space = 1
            else: # comment line
                mark = None
                line_space += 1
            instructions.append( (cmd,mark) )
        # TODO: calculate the extension-point of the block
        return instructions, self.c_plane

    def get_anchor(self):
        if (self.c_plane is not None) and isinstance(self.c_plane, ComplexPlane):
            return self.c_plane.n2p(0 + 0j)
        raise RuntimeError("ComposedInstruction was not typeset")
    
    def _to_vmobject(self, idx:int, text:str):
        style = STYLE.label.to_dict()
        if text.startswith('#'):
            obj = Tex(text[1:], tex_template=ib_template, **style)
        else:
            obj = MathTex(text, tex_template=ib_template, **style)
        x = self.indent
        y = idx + self.top_offset
        position = self.c_plane.n2p(x - self.v_space*y*1j)
        return obj.move_to(position, aligned_edge=LEFT)

    def _mark_cmd(self, instr_index:int, line_space:float):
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


def make_plain_axis(
        x_range, 
        y_range,
        position:NDArray,
        length_scale=1):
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
    origin = plane.n2p(0+0j)
    center = plane.get_center()
    offset = center - origin
    plane.move_to(position + offset)