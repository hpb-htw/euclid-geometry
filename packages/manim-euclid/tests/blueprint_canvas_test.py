import math
import os

import pytest
from manim_euclid import (BlueprintImg, BlueprintCanvas, Blueprint, STYLE,
                          render_manim_scene,
                          LabelPosition as LP,
                          VectorStyle, LabelStyle)
from manim import *


@pytest.fixture(autouse=True)
def also_write_poster_png(monkeypatch):
    """A plain `Scene` has no MNE_WRITE_PNG support, so add it for these tests."""
    if os.environ.get("MNE_WRITE_PNG") is None:
        return
    original = Scene.tear_down

    def tear_down(scene):
        original(scene)
        if not config.save_last_frame:
            BlueprintImg._also_write_png(scene)

    monkeypatch.setattr(Scene, "tear_down", tear_down)


def test_draw_point():
    # --8<-- [start:BlueprintCanvasDrawPoint]
    from manim_euclid import Blueprint, BlueprintCanvas, render_manim_scene
    axis = Blueprint.make_axis([0,3], [0,3])
    p = 2 + 2j; o = 0 + 0j
    class DrawPoint(Scene):
        def construct(self) -> None:
            canvas = BlueprintCanvas(self, axis)
            canvas.draw_point(p, FadeIn)
            canvas.draw_point(o, Create)
            self.wait()
    result = render_manim_scene(lambda: DrawPoint(), "BlueprintCanvasDrawPoint")
    assert result.exists()
    # --8<-- [end:BlueprintCanvasDrawPoint]


def test_add_label():
    # --8<-- [start:BlueprintCanvasAddLabel]
    from manim_euclid import (BlueprintCanvas, Blueprint, STYLE,
                              render_manim_scene,
                              LabelPosition as LP)
    axis = Blueprint.make_axis([0, 3], [0, 3])
    p = 1.5 + 1.5j
    class AddLabel(Scene):
        def construct(self) -> None:
            canvas = BlueprintCanvas(self, axis)
            canvas.draw_point(p)
            d = canvas.bp.map_point(p)
            style = STYLE.label
            mnLabel = MathTex("P", **style.to_dict())
            parts = 5
            an_unit = 360 / parts
            for i in range(0, parts):
                # label moves around point
                an = i * an_unit
                canvas.add_label(d, mnLabel, position=LP(0.5, an), animation=FadeIn)
            self.wait()
    result = render_manim_scene(lambda: AddLabel(), "BlueprintCanvasAddLabel")
    assert result.is_file()
    # --8<-- [end:BlueprintCanvasAddLabel]


def test_add_tex_label():
    # --8<-- [start:BlueprintCanvasAddTexLabel]
    from manim_euclid import (BlueprintCanvas, Blueprint,
                              render_manim_scene,
                              LabelPosition as LP)
    x_range = [0, 3]; y_range = [0, 3.5]
    axis = Blueprint.make_axis(x_range, y_range)
    p = 2+3j
    class Draw(Scene):
        def construct(self) -> None:
            canvas = BlueprintCanvas(self, axis)
            canvas.draw_point(p)
            d = canvas.bp.map_point(p)
            canvas.add_tex_label(d, r"\alpha", position=LP(0.5, 45), **{"fill_color": RED})
            canvas.add_tex_label(d, f"2 + 3i", position=LP(1, 180), animation=Create)
    result = render_manim_scene(lambda: Draw(), "BlueprintCanvasAddTexLabel")
    assert result.is_file()
    # --8<-- [end:BlueprintCanvasAddTexLabel]


def test_add_text_label():
    # --8<-- [start:BlueprintCanvasAddTextLabel]
    from manim_euclid import (BlueprintCanvas, Blueprint,
                              render_manim_scene,
                              LabelPosition as LP)
    x_range = [0, 3]; y_range = [0, 3.5]
    axis = Blueprint.make_axis(x_range, y_range)
    p = 2+3j
    class Draw(Scene):
        def construct(self) -> None:
            canvas = BlueprintCanvas(self, axis)
            canvas.draw_point(p)
            d = canvas.bp.map_point(p)
            canvas.add_text_label(d, r"Pkt mit Beschriftung: $\alpha$",
                                  position=LP(0.5, 90), **{"fill_color": RED})
            canvas.add_text_label(d, r"Koordinaten: $2 + 3i$",
                                  position=LP(2, 180), animation=Create)
            self.wait()
    result = render_manim_scene(lambda: Draw(), "BlueprintCanvasAddTextLabel")
    assert result.is_file()
    # --8<-- [end:BlueprintCanvasAddTextLabel]


def test_add_text_label_anchor():
    # --8<-- [start:BlueprintCanvasAddTextLabelAnchor]
    from manim_euclid import (BlueprintCanvas, Blueprint,
                              render_manim_scene,
                              LabelPosition as LP)
    x_range = [0, 3]; y_range = [0, 3.5]
    axis = Blueprint.make_axis(x_range, y_range, length_scale=0.5)
    p = 2+3j
    class Draw(Scene):
        def construct(self) -> None:
            canvas = BlueprintCanvas(self, axis)
            canvas.draw_point(p)
            d = canvas.bp.map_point(p)
            canvas.add_text_label(d, r"Pkt mit Beschriftung: $\alpha$",
                                  position=LP(r=1, d=90, a=RIGHT), **{"fill_color": RED})
            canvas.add_text_label(d, r"Koordinaten: $2 + 3i$",
                                  position=LP(r=2, d=180, a=DOWN), animation=Create)
            self.wait()
    result = render_manim_scene(lambda: Draw(), "BlueprintCanvasAddTextLabelAnchor")
    assert result.is_file()
    # --8<-- [end:BlueprintCanvasAddTextLabelAnchor]


def test_draw_label():
    # --8<-- [start:BlueprintCanvasDrawLabel]
    from manim_euclid import (BlueprintCanvas, Blueprint, STYLE,
                              render_manim_scene,
                              LabelPosition as LP)
    pt = 1 + 2j
    # scale down the grid size to test position
    axis = Blueprint.make_axis([-3, 3], [-3, 3], length_scale=.65)
    class Draw(Scene):
        def construct(self):
            canvas = BlueprintCanvas(self, axis)
            canvas.draw_point(pt, **{"fill_color": STYLE.scene.emphasis_color})
            canvas.draw_label(pt, r"$\scriptscriptstyle{(t:r)}$",
                              position=LP(d=180, r=0.5))
            canvas.draw_label(pt, f"$\\scriptscriptstyle{{ {pt} }}$",
                              position=LP(d=-90, r=0.5))
            # test direct draw
            parts = 10; R = 1; PHI = 1.618034; PI_2 = 2 / math.pi
            an_unit = 360/parts
            radius = lambda theta: R * (PHI**(PI_2*theta))
            for i in range(parts):
                t = i*an_unit
                r = radius(t*DEGREES)
                label_position = LP(d=t, r=r)
                # .draw_label uses `Blueprint.compute_axis_offset`
                # to calculate the coordinate of the label.
                label_coordinate = pt + Blueprint.compute_axis_offset(label_position)
                # position of the label without x-shift, to debug
                canvas.draw_point(label_coordinate)

                # place the label at the position as calculated above,
                # but with some extra x-shift
                if t < 180: x_shift = .85
                else: x_shift = -1
                shifted_position = LP(d=t, r=r, x_shift=x_shift)
                # draw the label at the position with x-shift
                l = f"$\\scriptscriptstyle{{ ({t:g}:{r:.2f}) }}$"
                canvas.draw_label(pt, l, position=shifted_position)

            self.wait()
    result = render_manim_scene(lambda: Draw(), "BlueprintCanvasDrawLabel")
    assert result.is_file()
    # --8<-- [end:BlueprintCanvasDrawLabel]


def test_draw_points():
    # --8<-- [start:BlueprintCanvasDrawPoints]
    import manim as mn
    from manim_euclid import Blueprint, BlueprintCanvas, render_manim_scene

    points = [i + i*1j for i in range(6)]
    axis = Blueprint.make_axis([0, 5], [0,5])

    class DrawPoints(mn.Scene):
        def construct(self) -> None:
            canvas = BlueprintCanvas(self, axis)
            canvas.draw_points(points, animation=mn.FadeIn)

    video = render_manim_scene(lambda: DrawPoints(), "BlueprintCanvasDrawPoints")
    assert video.exists()
    # --8<-- [end:BlueprintCanvasDrawPoints]


def test_draw_labeled_point():
    # --8<-- [start:BlueprintCanvasDrawLabeledPoint]
    axis = Blueprint.make_axis([-4,4], [-4, 4])
    point = 0+0j
    text = r"O=(0,0)"
    class Draw(Scene):
        def construct(self) -> None:
            canvas = BlueprintCanvas(self, axis)
            anchors = [LEFT, DL, DOWN, DR, RIGHT, UR, UP, UL]
            u = 360/len(anchors)
            for i, anchor in enumerate(anchors):
                canvas.draw_labeled_point(
                    (point, text, LP(3, d=i*u, a=anchor)),
                    animation=Create
                )
            self.wait()
    video = render_manim_scene(lambda: Draw(), "BlueprintCanvasDrawLabeledPoint")
    assert video.exists()
    # --8<-- [end:BlueprintCanvasDrawLabeledPoint]


def test_draw_labeled_points():
    # --8<-- [start:BlueprintCanvasDrawLabeledPoints]
    n = 3
    an_unit = 360/(n+1)
    points = [(-i + i*1j, f"P_{i}", LP(d=an_unit*i)) for i in range(n+1)]
    reverted_points = [(i-n + i*1j, f"I_{i}") for i in range(n+1)]
    axis = Blueprint.make_axis([-n,0], [0, n])
    class Draw(Scene):
        def construct(self) -> None:
            canvas = BlueprintCanvas(self, axis)
            canvas.draw_labeled_points(points, animation=FadeIn)
            canvas.draw_labeled_points(reverted_points, animation=FadeIn)
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintCanvasDrawLabeledPoints")
    assert result.is_file()
    # --8<-- [end:BlueprintCanvasDrawLabeledPoints]


def test_draw_line_k_relative():
    # --8<-- [start:BlueprintCanvasDrawLine]
    pa = 2.5 + 3.5j; pb = 0.5 + 4.5j
    axis = Blueprint.make_axis([0,3],[0,5])
    class Draw(Scene):
        def construct(self) -> None:
            canvas = BlueprintCanvas(self, axis)
            canvas.draw_points([pa, pb], animation=FadeIn)
            canvas.draw_line((pa,pb), animation=Create)
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintCanvasDrawLine")
    assert result.is_file()
    # --8<-- [end:BlueprintCanvasDrawLine]


def test_draw_line_k_not_relative():
    # --8<-- [start:BlueprintCanvasDrawLineKNotRelative]
    pa = 2.5 + 3.5j; pb = 0.5 + 4.5j
    axis = Blueprint.make_axis([0,3],[0,5])
    class Draw(Scene):
        def construct(self) -> None:
            canvas = BlueprintCanvas(self, axis)
            canvas.draw_points([pa, pb], animation=FadeIn)
            canvas.draw_line((pa,pb), k=(1, 1.5), k_is_relative=False, animation=Create)
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintCanvasDrawLineKNotRelative")
    assert result.is_file()
    # --8<-- [end:BlueprintCanvasDrawLineKNotRelative]


def test_draw_lines():
    # --8<-- [start:BlueprintCanvasDrawLines]
    import math
    pa = 0 + 0j; radius = 1.5
    parts = 5
    unit = 2*math.pi / parts
    radial_fn = lambda i: math.cos(i*unit) + math.sin(i*unit)*1j
    radial = [(pa, radius*radial_fn(i)) for i in range(parts)]

    axis = Blueprint.make_axis([-radius,radius],[-radius,radius])
    class Draw(Scene):
        def construct(self) -> None:
            canvas = BlueprintCanvas(self, axis)
            canvas.draw_point(pa)
            canvas.draw_lines(radial, k=0.7, animation=FadeIn)
            for l in radial:
                canvas.draw_line(l, k=0.2, animation=Create, **{'stroke_color': RED})
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintCanvasDrawLines")
    assert result.is_file()
    # --8<-- [end:BlueprintCanvasDrawLines]


def test_draw_segment():
    # --8<-- [start:BlueprintCanvasDrawSegment]
    pa = 2.5 + 3.5j; pb = 0.5 + 1.5j
    axis = Blueprint.make_axis([0,3],[0,5])
    class Draw(Scene):
        def construct(self) -> None:
            canvas = BlueprintCanvas(self, axis)
            canvas.draw_points([pa, pb], animation=FadeIn)
            canvas.draw_segment((pa,pb), animation=Create)
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintCanvasDrawSegment")
    assert result.is_file()
    # --8<-- [end:BlueprintCanvasDrawSegment]


def test_draw_segments():
    # --8<-- [start:BlueprintCanvasDrawSegments]
    pa = 2.5 + 3.5j; pb = 0.5 + 1.5j
    axis = Blueprint.make_axis([-3,3],[-4,4])
    class Draw(Scene):
        def construct(self) -> None:
            canvas = BlueprintCanvas(self, axis)
            canvas.draw_points([pa, pb], animation=FadeIn)
            canvas.draw_segments([(pa,pb), (-pa, -pb)], animation=Create)
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintCanvasDrawSegments")
    assert result.is_file()
    # --8<-- [end:BlueprintCanvasDrawSegments]


def test_draw_vector():
    # --8<-- [start:BlueprintCanvasDrawVector]
    pa = 2.5 + 3.5j; pb = 0.5 + 4.5j; po = 0 + 0j
    axis = Blueprint.make_axis([0,3],[0,5])
    class Draw(Scene):
        def construct(self) -> None:
            canvas = BlueprintCanvas(self, axis)
            canvas.draw_point(po)
            canvas.draw_points([pa, pb], animation=FadeIn)
            vector_style = VectorStyle()
            vector_style.tip_length = 0.4
            vector_style.tip_width = 0.125
            canvas.draw_vector((pa,pb), animation=GrowArrow, **vector_style.to_dict())
            canvas.draw_vector((po,pb), animation=GrowArrow)
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintCanvasDrawVector")
    assert result.is_file()
    # --8<-- [end:BlueprintCanvasDrawVector]


def test_draw_labeled_vector():
    # --8<-- [start:BlueprintCanvasDrawLabeledVector]
    from manim_euclid import VectorStyle, LabelStyle, LabelPosition as LP
    pa = 2 + 0.5j; pb = 0.5 + 4.5j
    axis = Blueprint.make_axis([0,3],[0,5])
    class Draw(Scene):
        def construct(self) -> None:
            canvas = BlueprintCanvas(self, axis)
            canvas.draw_point(0+0j)
            canvas.draw_points([pa, pb], animation=FadeIn)
            vector_style = VectorStyle()
            vector_style.stroke_width = 8
            label_style = LabelStyle()
            label_style.fill_color = ManimColor("#FF0000")
            canvas.draw_labeled_vector((pa,pb), r"\vec{v}",
                                       proportion=0.75, position=LP(0.5,80),
                                       animation=FadeIn,
                                       vector_style=vector_style.to_dict(),
                                       label_style=label_style.to_dict())
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintCanvasDrawLabeledVector")
    assert result.is_file()
    # --8<-- [end:BlueprintCanvasDrawLabeledVector]


def test_draw_polygon():
    # --8<-- [start:BlueprintCanvasDrawPolygon]
    parts = 5
    unit = (2*math.pi)/parts
    l = 2.5
    phi = lambda i: i*unit + math.pi/4
    x = lambda i: l*math.cos(phi(i))
    y = lambda i: l*math.sin(phi(i))*1j
    points = [x(i) + y(i) for i in range(parts)]
    axis = Blueprint.make_axis([-l,l], [-l, l])
    class Draw(Scene):
        def construct(self) -> None:
            canvas = BlueprintCanvas(self, axis)
            canvas.draw_points(points)
            canvas.draw_polygon(points, animation=Create)
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintCanvasDrawPolygon")
    assert result.is_file()
    # --8<-- [end:BlueprintCanvasDrawPolygon]


def test_draw_circle():
    # --8<-- [start:BlueprintCanvasDrawCircle]
    c = 2.5 + 2.5j
    t = 0 + 0j
    axis = Blueprint.make_axis([0, 5], [0, 5], length_scale=0.8)
    class Draw(Scene):
        def construct(self) -> None:
            canvas = BlueprintCanvas(self, axis)
            canvas.draw_points([c, t])
            canvas.draw_circle((c, t), animation=Create)
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintCanvasDrawCircle")
    assert result.is_file()
    # --8<-- [end:BlueprintCanvasDrawCircle]


def test_draw_circles():
    # --8<-- [start:BlueprintCanvasDrawCircles]
    import math
    pt = 0+0j; radius = 2
    parts = 5
    unit = 2*math.pi/parts
    center = lambda i: math.cos(i*unit) + math.sin(i*unit)*1j
    circles = [(radius*center(i), pt) for i in range(parts)]

    axis = Blueprint.make_axis([-radius, radius], [-radius, radius], length_scale=0.8)
    class Draw(Scene):
        def construct(self) -> None:
            canvas = BlueprintCanvas(self, axis)
            canvas.draw_point(pt)
            canvas.draw_circles(circles, animation=Create)
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintCanvasDrawCircles")
    assert result.is_file()
    # --8<-- [end:BlueprintCanvasDrawCircles]


def test_draw_compass():
    # --8<-- [start:BlueprintCanvasDrawCompass]
    c = 0 + 0j; d = 3 + 3j
    t = 4 + 2j
    axis = Blueprint.make_axis([0,4],[0,3])
    compass_arrow_style = {
        'stroke_color': RED_B,
        'fill_color': BLUE_B
    }
    class Draw(Scene):
        def construct(self) -> None:
            canvas = BlueprintCanvas(self, axis)
            canvas.draw_points([c, d], FadeIn)
            canvas.draw_compass((c,t), (5,5),
                animation_time=0.5,
                # draw the compass arrow at 1/4 the trace (after animation)
                draw_arrow_at_position=0.25,
                arrow_style=compass_arrow_style
            )
            canvas.draw_compass(
                (d,t), (10,10),
                animation_time=0.5,
                # draw the compass arrow at the end of the trace (after animation)
                draw_arrow_at_position=1,
            )
            canvas.draw_point(t, FadeIn)
    result = render_manim_scene(lambda: Draw(), "BlueprintCanvasDrawCompass")
    assert result.is_file()
    # --8<-- [end:BlueprintCanvasDrawCompass]