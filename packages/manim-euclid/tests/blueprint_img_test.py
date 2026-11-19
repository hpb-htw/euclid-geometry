from manim_euclid import (BlueprintImg, Blueprint, STYLE,
                          render_manim_scene, render_manim_image,
                          LabelPosition as LP)
from manim import *

def test_draw_points():
    axis = Blueprint.make_axis([0, 5], [0,5])
    points = [ i + i*1j for i in range(6)]

    class DrawPoints(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_points(*points)

    video = render_manim_scene(lambda : DrawPoints(), "BlueprintImgDrawPoints")
    assert video.exists()

def test_add_label():
    axis = Blueprint.make_axis([0, 3], [0, 3])
    p = 1.5 + 1.5j
    class AddLabel(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            d = self.draw_point(p)
            style = STYLE.label
            mnLabel = MathTex("P", **style.to_dict())
            partes = 5
            an_unit = 360 / partes
            for i in range(0, partes):
                # label moves around point
                an = i * an_unit
                l = self.add_label(d, mnLabel, position=LP(0.5, an), animation=FadeIn)
            self.wait()


    video = render_manim_scene(lambda: AddLabel(), "BlueprintImgAddLabel")
    assert video.is_file()

def test_add_tex_label():
    x_range = [0, 3]; y_range = [0, 3.5]
    axis = Blueprint.make_axis(x_range, y_range)
    p = 2+3j
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            d = self.draw_point(p)
            self.add_tex_label(d, r"\alpha", position=LP(0.5, 45), **{"fill_color": RED})
            self.add_tex_label(d, f"2 + 3i", position=LP(1  ,180), animation=Create)

    result = render_manim_scene(lambda: Draw(), "BlueprintImgAddTexLabel")
    assert result.is_file()

def test_add_text_label():
    x_range = [0, 3]; y_range = [0, 3.5]
    axis = Blueprint.make_axis(x_range, y_range)
    p = 2+3j
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            d = self.draw_point(p)
            self.add_text_label(d, r"Pkt mit Beschriftung: $\alpha$",
                                position=LP(0.5, 90), **{"fill_color": RED})
            self.add_text_label(d, r"Koordinaten: $2 + 3i$",
                                position=LP(2  ,180), animation=Create)
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintImgAddTexLabel")
    assert result.is_file()

def test_draw_labeled_points():
    n = 3
    an_unit = 360/(n+1)
    points = [ (-i + i*1j, f"P_{i}", LP(dir=an_unit*i)) for i in range(n+1)]
    axis = Blueprint.make_axis([-n,0], [0, n])
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_labeled_points(*points, animation=FadeIn)
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintImgDrawLabeledPoints")
    assert result.is_file()

























