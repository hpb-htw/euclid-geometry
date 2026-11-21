import math

from manim_euclid import (BlueprintImg, Blueprint, STYLE,
                          render_manim_scene, render_manim_image,
                          LabelPosition as LP,
                          VectorStyle, LabelStyle)
from manim import *




def test_draw_points():
    axis = Blueprint.make_axis([0, 5], [0,5])
    points = [ i + i*1j for i in range(6)]

    class DrawPoints(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_points(points, animation=FadeIn)

    video = render_manim_scene(lambda : DrawPoints(), "BlueprintImgDrawPoints")
    assert video.exists()

def test_draw_labeled_point():
    axis = Blueprint.make_axis([-4,4], [-4, 4])
    point = 0+0j
    text = r"O=(0,0)"
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            anchors = [LEFT, DL, DOWN, DR, RIGHT, UR, UP, UL]
            u = 360/len(anchors)
            direction = lambda i: i*u
            anchor = lambda i: anchors[i]
            for i in range(len(anchors)) :
                self.draw_labeled_point(
                    (point, text, LP(3, dir=direction(i), a=anchor(i) ) ),
                    animation=Create
                )
            self.wait()
    video = render_manim_scene(lambda: Draw(), "BlueprintImgDrawLabeledPoint")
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
    points = [ (-i + i*1j, f"P_{i}", LP(dir=an_unit*i)) for i in range(n+1) ]
    reverted_points = [ (i-n + i*1j, f"I_{i}")            for i in range(n+1) ]
    axis = Blueprint.make_axis([-n,0], [0, n])
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_labeled_points(points, animation=FadeIn)
            self.draw_labeled_points(reverted_points, animation=FadeIn)
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintImgDrawLabeledPoints")
    assert result.is_file()

def test_draw_line():
    pa = 2.5 + 3.5j; pb = 0.5 + 4.5j
    axis = Blueprint.make_axis([0,3],[0,5])
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_points([pa, pb], animation=FadeIn )
            self.draw_line( (pa,pb), animation=Create )
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintImgDrawLine")
    assert result.is_file()


def test_draw_segment():
    pa = 2.5 + 3.5j; pb = 0.5 + 1.5j
    axis = Blueprint.make_axis([0,3],[0,5])
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_points( [pa, pb], animation=FadeIn )
            self.draw_segment( (pa,pb), animation=Create )
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintImgDrawSegment")
    assert result.is_file()

def test_draw_segments():
    pa = 2.5 + 3.5j; pb = 0.5 + 1.5j
    axis = Blueprint.make_axis([-3,3],[-4,4])
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_points([pa, pb], animation=FadeIn )
            self.draw_segments( [(pa,pb), (-pa, -pb)], animation=Create )
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintImgDrawSegments")
    assert result.is_file()

def test_draw_vector():
    pa = 2.5 + 3.5j; pb = 0.5 + 4.5j
    axis = Blueprint.make_axis([0,3],[0,5])
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_point( 0+0j )
            self.draw_points([pa, pb], animation=FadeIn )
            self.draw_vector( (pa,pb), animation=GrowArrow )
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintImgDrawVector")
    assert result.is_file()

def test_draw_labeled_vector():
    pa = 2 + 0.5j; pb = 0.5 + 4.5j
    axis = Blueprint.make_axis([0,3],[0,5])
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_point( 0+0j )
            self.draw_points([pa, pb], animation=FadeIn )
            vector_style = VectorStyle()
            vector_style.stroke_width = 8
            label_style = LabelStyle()
            label_style.fill_color = "#FF0000"
            self.draw_labeled_vector( (pa,pb), r"\vec{v}",
                                      proportion=0.75, position=LP(0.5,80),
                                      animation=FadeIn,
                                      vector_style=vector_style.to_dict(),
                                      label_style=label_style.to_dict()
                                      )
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintImgDrawLabeledVector")
    assert result.is_file()


def test_draw_polygon():
    parts = 5
    unit = (2*math.pi)/parts
    l = 2.5
    phi = lambda i : i*unit + math.pi/4
    x = lambda i : l*math.cos(phi(i))
    y = lambda i : l*math.sin(phi(i))*1j
    points = [ x(i) +  y(i) for i in range(parts) ]
    axis = Blueprint.make_axis([-l,l], [-l, l])
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_points(points)
            self.draw_polygon(points, animation=Create)
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintImgDrawPolygon")
    assert result.is_file()


def test_draw_circle():
    c = 2.5 + 2.5j
    t = 0 + 0j
    axix = Blueprint.make_axis([0, 5], [0, 5], length_scale=0.8)
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axix)
            self.draw_circle( (c, t), animation=Create )
            self.draw_points([c, t])
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintImgDrawCircle")
    assert result.is_file()














