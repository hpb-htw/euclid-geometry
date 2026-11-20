from .blueprint_image import BlueprintImage
from .blueprint import Blueprint, LabelPosition
from .blueprint_img import BlueprintImg, render_manim_scene, render_manim_image

# from .blueprint import Blueprint
from .style import (STYLE, styling, merge,
                    AxisStyle, BackgroundLineStyle, LineStyle, DotStyle,
                    VectorStyle, LabelStyle, SceneStyle, Style
                    )

__all__ = [
    "Blueprint", "LabelPosition",
    "BlueprintImage", # replace
    "BlueprintImg",   # replacement of BlueprintImage
    "render_manim_image", "render_manim_scene",
    # Styling
    "STYLE",
    "styling", "merge",
    "AxisStyle", "BackgroundLineStyle", "LineStyle", "VectorStyle",
    "DotStyle", "LabelStyle", "SceneStyle", "Style",
]


