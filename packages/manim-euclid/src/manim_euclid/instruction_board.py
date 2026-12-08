from click import style
from manim_euclid.style import STYLE
from manim import (ComplexPlane, VGroup, 
    Tex, TexTemplate, MathTex, 
    LEFT, DL, VMobject
)

ib_template = TexTemplate()
ib_template.add_to_preamble(r"""
\usepackage{amsthm}
\usepackage{nicefrac}
\newcommand{\procname}[1]{\mathsf{#1}}
\newcommand{\segment}[1]{\overline{#1}}
\newcommand{\gegeben}{\text{geg.:~}}
\newcommand{\realSet}{\mathbb{R}}
""")

class InstructionBoard:
    r"""Utility class to typeset instructions like description of algorithms
    """

    def __init__(self, axis:tuple[ComplexPlane, VGroup]):
        """reuse [Blueprint.make_axis][manim_euclid.Blueprint.make_axis]

        Parameters
        ----------
        axis : tuple[ComplexPlane, VGroup]
            _description_
        """
        self.complex_plane = axis[0]
        self.grid = axis[1]
        self.instruction_index = 0
        self.nol_last_instruction = 1
        self.pre_condition_indent = 0.5
        self.instruction_indent = 1 # 1 Length unit on complex
        self.instruction_vspace = 0.55
        pass

    def typeset_title(self, title:str) -> MathTex:
        r"""set title of the instruction board. 
        It also type the title on scene.

        Parameters
        ----------
        title:
            title of the instruction board
        """
        style = STYLE.label
        mn_title = MathTex(title, tex_template=ib_template, **style.to_dict() )
        target = self.complex_plane.c2p(0, 0)
        mn_title.move_to(target, aligned_edge=DL)
        return mn_title

    def typeset_precondition(self, condition:str) -> tuple[MathTex, VMobject]:
        r"""Appends the pre-condition into board

        Parameters
        ----------
        condition : str
            one-line Tex instruction, for example `\gegeben A, B`

        Returns
        -------
        MathTex
            an MathTex object at the correct position relative to `self.complex_plane`
        """        
        self.instruction_index += 1
        style = STYLE.label
        mn_tex = MathTex(condition, tex_template=ib_template, **style.to_dict() )
        target = self.complex_plane.c2p(
            self.pre_condition_indent, -self.instruction_vspace
        )
        mn_tex.move_to(target, aligned_edge=DL)
        mark = self._typeset_condition_mark()
        self.nol_last_instruction = 1
        return mn_tex, mark

    def typeset_instruction(self, instruction:str)  -> tuple[MathTex, VMobject]:
        """Append the new single line instruction into board

        Parameters
        ----------
        instruction : str
            the instruction, is typeset by [`manim.MathTex`][manim.mobject.text.tex_mobject.MathTex]
        """        
        self.instruction_index += 1
        style = STYLE.label
        mn_tex = MathTex(instruction, tex_template=ib_template, **style.to_dict() )
        target = self.complex_plane.c2p( 
             self.instruction_indent, 
            -self.instruction_index*self.instruction_vspace 
        )
        mn_tex.move_to(target, aligned_edge=DL)
        mark = self._typeset_mark()
        self.nol_last_instruction = 1
        return mn_tex, mark

    def typeset_comment(self, comment:str) -> MathTex:
        """Appends one-line comment into the board.

        Parameters
        ----------
        comment : str
            comment to be add, is typeset by [`manim.Tex`][manim.mobject.text.tex_mobject.Tex]
        """        
        self.instruction_index += 1
        style = STYLE.label
        mn_tex = Tex(comment, tex_template=ib_template, **style.to_dict() )
        target = self.complex_plane.c2p( 
             self.instruction_indent, 
            -self.instruction_index*self.instruction_vspace 
        )
        mn_tex.move_to(target, aligned_edge=DL)
        self.nol_last_instruction += 1
        return mn_tex

    def typeset_composed_instruction(self):
        pass

    def quod_erat_demonstrandum(self)  -> tuple[MathTex, VMobject]:
        """Instructions are finished
        """
        self.last_line_idx = self.instruction_index
        self.instruction_index += 1
        style = STYLE.label
        mn_tex = MathTex(r"\qed", tex_template=ib_template, **style.to_dict() )
        target = self.complex_plane.c2p( 
             self.instruction_indent, 
            -self.instruction_index*self.instruction_vspace 
        )
        mn_tex.move_to(target, aligned_edge=DL)
        mark = self._typeset_mark()
        return mn_tex, mark

    def _typeset_mark(self) -> VMobject:
        offset_factor = 0.25
        v_distance = self.nol_last_instruction + offset_factor
        y0 = (self.instruction_index- v_distance)*self.instruction_vspace
        x0 = self.pre_condition_indent/2
        start_pt = x0 - y0*1j
        y1 = (self.instruction_index - offset_factor)*self.instruction_vspace
        mid_point = x0 - y1*1j
        end_point = 0.75*self.instruction_indent - y1*1j
        # make a polyline
        points = [start_pt, mid_point, end_point]
        corners = [self.complex_plane.n2p(p) for p in points]
        polyline = VMobject(**STYLE.algorithms_decorate.to_dict())
        polyline.set_points_as_corners(corners)
        return polyline

    def _typeset_condition_mark(self) -> VMobject:
        y0 = (self.instruction_index- 0.75)*self.instruction_vspace 
        x0 = self.pre_condition_indent/2
        start_pt = x0 - y0*1j
        y1 = (self.instruction_index - 0.25)*self.instruction_vspace
        mid_point = x0 - y1*1j
        # make a vertical line
        points = [start_pt, mid_point]
        corners = [self.complex_plane.n2p(p) for p in points]
        polyline = VMobject(**STYLE.algorithms_decorate.to_dict())
        polyline.set_points_as_corners(corners)
        return polyline

class ComposedInstruction:
    def get_vgroup(self):
        pass
    def replay(self):
        pass

class ConditionalInstruction(ComposedInstruction):
    pass