from .blueprint import Blueprint, LabelPosition
from .blueprint_img import BlueprintImg, render_manim_scene, render_manim_image

# from .blueprint import Blueprint
from .style import (STYLE, styling, merge, use_color_scheme,
                    AxisStyle, BackgroundLineStyle, LineStyle, DotStyle,
                    VectorStyle, LabelStyle, SceneStyle, Style
                    )
from .color_brewer import(ColorBrewer)

__all__ = [
    "Blueprint", "LabelPosition",
    "BlueprintImg",   # replacement of BlueprintImage
    "render_manim_image", "render_manim_scene",
    # Styling
    "STYLE", "ColorBrewer",
    "use_color_scheme", "styling", "merge",
    "AxisStyle", "BackgroundLineStyle", "LineStyle", "VectorStyle",
    "DotStyle", "LabelStyle", "SceneStyle", "Style",
]


