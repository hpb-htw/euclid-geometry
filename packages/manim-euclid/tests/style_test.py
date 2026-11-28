from manim_euclid import Style, STYLE, styling


def test_customize_style():
    # --8<-- [start:StyleCustomizeStyle]
    custom = Style()
    custom.dot.radius = 0.1
    assert str(STYLE.dot.radius) == "0.05"
    with styling(custom):
        assert str(STYLE.dot.radius) == "0.1"
        assert str(STYLE.axis.font_size) == "24"
    # --8<-- [end:StyleCustomizeStyle]

