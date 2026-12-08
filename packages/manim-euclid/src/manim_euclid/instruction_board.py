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
    pass
    