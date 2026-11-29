from manim import ManimColor
from manim_euclid.style import COLOR_MAP, use_color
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

def test_dummy2():
    #c = STYLE.line
    c = COLOR_MAP.line
    d = asdict(c)
    print(d)

def test_merge():
    c = {'stroke_color': "#aabbdd"}
    d = merge(STYLE.line , c)
    d.to_dict()


def test_use_color():
    c = COLOR_MAP.line
    print(c)
    use_color(ColorBrewer.ANNA)    
    print(c)
