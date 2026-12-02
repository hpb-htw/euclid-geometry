from manim import ManimColor
from manim_euclid.style import COLOR_MAP, use_color_scheme
from manim_euclid import Style, STYLE, styling, merge, ColorBrewer
from dataclasses import asdict


def test_customize_style():
    # --8<-- [start:StyleCustomizeStyle]
    custom = Style()
    custom.dot.radius = 0.1
    assert str(STYLE.dot.radius) == "0.05"
    with styling(custom):
        assert str(STYLE.dot.radius) == "0.1"
        assert str(STYLE.axis.font_size) == "24"
    # --8<-- [end:StyleCustomizeStyle]


def test_merge():
    c = {'stroke_color': "#aabbdd"}
    d = merge(STYLE.line , c)
    e = d.to_dict()
    assert e['stroke_color'] == c['stroke_color']

def test_use_color():
    c = COLOR_MAP.line
    use_color_scheme(ColorBrewer().GINGER)    
    d = str(c) # resolve value
    assert d == ColorBrewer().GINGER.color_objects[0]
    use_color_scheme(ColorBrewer().ANNA)    
    e = str(c)
    assert e == ColorBrewer().ANNA.color_objects[0]
