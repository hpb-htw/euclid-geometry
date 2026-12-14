from .blueprint import Blueprint, LabelPosition
from .blueprint_img import (
    BlueprintImg, 
    render_manim_scene, render_manim_image
)

from .blueprint_canvas import BlueprintCanvas


from .composed_instruction import (
    Procedure, Decoratable, InstructionBlock, DecoratorInstruction
)

# from .blueprint import Blueprint
from .style import (STYLE, styling, merge, use_color_scheme,
                    Style,
                    # A...
                    AlgorithmsDecorationLineStyle, AxisStyle, 
                    # B...
                    BackgroundLineStyle,
                    # C...
                    CircleStyle, CompassArrowStyle, CompassStyle,
                    # D...
                    DotStyle, 
                    # G...
                    GridStyle,
                    # L...
                    LabelStyle, LineStyle, 
                    # P...
                    PolygonStyle,
                    # S...
                    SceneStyle,
                    # V...
                    VectorStyle,
                    )
from .color_brewer import(ColorBrewer)

__all__ = [
    "Blueprint", "LabelPosition",
    "BlueprintImg", 
    "BlueprintCanvas",
    "render_manim_image", "render_manim_scene",
    "Procedure", "Decoratable","InstructionBlock", "DecoratorInstruction",
    # Styling
    "STYLE", "ColorBrewer",
    "use_color_scheme", "styling", "merge",
    "Style",
    "AlgorithmsDecorationLineStyle",
    "AxisStyle", 
    "BackgroundLineStyle", 
    "CircleStyle", "CompassArrowStyle", "CompassStyle"
    "DotStyle",
    "GridStyle",
    "LabelStyle", "LineStyle",
    "PolygonStyle",
    "SceneStyle",
    "VectorStyle"
]


