import math

from manim_euclid import (BlueprintImg, Blueprint, STYLE,
                          render_manim_scene, render_manim_image,
                          LabelPosition as LP,
                          VectorStyle, LabelStyle)
from manim import *

def test_draw_point():
    # --8<-- [start:BlueprintDrawPoint]
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0,3], [0,3])
    p = 2 + 2j; o = 0 + 0j
    class DrawPoint(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_point(p, FadeIn)
            self.draw_point(o, Create)
            self.wait()
    result = render_manim_scene(lambda : DrawPoint(), "BlueprintDrawPoint")
    assert result.exists()
    # --8<-- [end:BlueprintDrawPoint]

def test_add_label():
    # --8<-- [start:BlueprintImgAddLabel]
    from manim_euclid import (BlueprintImg, Blueprint, STYLE,
                              render_manim_scene,
                              LabelPosition as LP)
    axis = Blueprint.make_axis([0, 3], [0, 3])
    p = 1.5 + 1.5j
    class AddLabel(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_point(p)
            d = self.bp.map_point(p)
            style = STYLE.label
            mnLabel = MathTex("P", **style.to_dict())
            parts = 5
            an_unit = 360 / parts
            for i in range(0, parts):
                # label moves around point
                an = i * an_unit
                self.add_label(d, mnLabel, position=LP(0.5, an), animation=FadeIn)
            self.wait()
    result = render_manim_scene(lambda: AddLabel(), "BlueprintImgAddLabel")
    assert result.is_file()
    # --8<-- [end:BlueprintImgAddLabel]

def test_add_tex_label():
    # --8<-- [start:BlueprintImgAddTexLabel]
    from manim_euclid import (BlueprintImg, Blueprint, STYLE,
                              render_manim_scene,
                              LabelPosition as LP)
    x_range = [0, 3]; y_range = [0, 3.5]
    axis = Blueprint.make_axis(x_range, y_range)
    p = 2+3j
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_point(p)
            d = self.bp.map_point(p)
            self.add_tex_label(d, r"\alpha", position=LP(0.5, 45), **{"fill_color": RED})
            self.add_tex_label(d, f"2 + 3i", position=LP(1  ,180), animation=Create)
    result = render_manim_scene(lambda: Draw(), "BlueprintImgAddTexLabel")
    assert result.is_file()
    # --8<-- [end:BlueprintImgAddTexLabel]

def test_add_text_label():    
    # --8<-- [start:BlueprintImgAddTextLabel]
    from manim_euclid import (BlueprintImg, Blueprint, STYLE,
                              render_manim_scene,
                              LabelPosition as LP)
    x_range = [0, 3]; y_range = [0, 3.5]
    axis = Blueprint.make_axis(x_range, y_range)
    p = 2+3j
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_point(p)
            d = self.bp.map_point(p)
            self.add_text_label(d, r"Pkt mit Beschriftung: $\alpha$",
                                position=LP(0.5, 90), **{"fill_color": RED})
            self.add_text_label(d, r"Koordinaten: $2 + 3i$",
                                position=LP(2  ,180), animation=Create)
            self.wait()
    result = render_manim_scene(lambda: Draw(), "BlueprintImgAddTextLabel")
    assert result.is_file()
    # --8<-- [end:BlueprintImgAddTextLabel]

def test_add_text_label_anchor():    
    # --8<-- [start:BlueprintImgAddTextLabelAnchor]
    from manim_euclid import (BlueprintImg, Blueprint, STYLE,
                              render_manim_scene,
                              LabelPosition as LP)
    x_range = [0, 3]; y_range = [0, 3.5]
    axis = Blueprint.make_axis(x_range, y_range, length_scale=0.5)
    p = 2+3j
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_point(p)
            d = self.bp.map_point(p)
            self.add_text_label(d, r"Pkt mit Beschriftung: $\alpha$",
                                position=LP(r= 1,d=90, a=RIGHT), **{"fill_color": RED})
            self.add_text_label(d, r"Koordinaten: $2 + 3i$",
                                position=LP(r= 2  ,d=180, a=DOWN), animation=Create)
            self.wait()
    result = render_manim_scene(lambda: Draw(), "BlueprintImgAddTextLabelAnchor")
    assert result.is_file()
    # --8<-- [end:BlueprintImgAddTextLabelAnchor]

def test_draw_label():
    # --8<-- [start:BlueprintImgDrawLabel]
    from manim_euclid import (BlueprintImg, Blueprint, STYLE,
                              render_manim_scene,
                              LabelPosition as LP)
    pt = 1 + 2j
    # scale down the grid size to test position
    axis = Blueprint.make_axis([-3, 3], [-3, 3], length_scale=.65)
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_point(pt, **{"fill_color":STYLE.scene.emphasis_color})
            self.draw_label(pt, r"$\scriptscriptstyle{(t:r)}$", 
                                position=LP(d=180, r=0.5))
            self.draw_label(pt, f"$\\scriptscriptstyle{{ {pt} }}$", 
                                position=LP(d=-90, r=0.5))
            # test direct draw
            parts = 10; R = 1; PHI = 1.618034; PI_2 = 2 /math.pi
            an_unit = 360/parts
            radius =  lambda theta :  R * (PHI**(PI_2*theta))
            for i in range(parts):
                t = i*an_unit
                r = radius(t*DEGREES)                
                label_position = LP(d=t, r=r)
                # .draw_label use `bp.compute_dot_coordinate`
                #             to calculate the coordinate of the label.
                label_coordinate = Blueprint.compute_axis_offset(label_position)                
                # position of the label without x-shift, to debug
                self.draw_point(label_coordinate)
                
                # place the label at the position as calculated above, 
                # but with some extra x-shift
                if t < 180: x_shift = .85
                else: x_shift = -1
                shifted_position = LP(d=t, r=r, x_shift=x_shift)
                # draw the label at the position with x-shift
                l = f"$\\scriptscriptstyle{{ ({t:g}:{r:.2f}) }}$"                
                self.draw_label(pt, l, position=shifted_position)
                
            self.wait()
    result = render_manim_scene(lambda: Draw(), "BlueprintImgDrawLabel")
    assert result.is_file()
    # --8<-- [end:BlueprintImgDrawLabel]


def test_draw_points():
    # --8<-- [start:BlueprintImgDrawPoints]
    import manim as mn
    from euclid_geometry import Point, Line
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    
    points = [ i + i*1j for i in range(6)]
    axis = Blueprint.make_axis([0, 5], [0,5])
    
    class DrawPoints(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_points(points, animation=mn.FadeIn)

    video = render_manim_scene(lambda : DrawPoints(), "BlueprintImgDrawPoints")
    assert video.exists()
    # --8<-- [end:BlueprintImgDrawPoints]

def test_draw_labeled_point():
    # --8<-- [start:BlueprintImgDrawLabeledPoint]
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
                    (point, text, LP(3, d=direction(i), a=anchor(i) ) ),
                    animation=Create
                )
            self.wait()
    video = render_manim_scene(lambda: Draw(), "BlueprintImgDrawLabeledPoint")
    assert video.exists()
    # --8<-- [end:BlueprintImgDrawLabeledPoint]


def test_draw_labeled_points():
    # --8<-- [start:BlueprintImgDrawLabeledPoints]
    n = 3
    an_unit = 360/(n+1)
    points = [ (-i + i*1j, f"P_{i}", LP(d=an_unit*i)) for i in range(n+1) ]
    reverted_points = [ (i-n + i*1j, f"I_{i}")          for i in range(n+1) ]
    axis = Blueprint.make_axis([-n,0], [0, n])
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_labeled_points(points, animation=FadeIn)
            self.draw_labeled_points(reverted_points, animation=FadeIn)
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintImgDrawLabeledPoints")
    assert result.is_file()
    # --8<-- [end:BlueprintImgDrawLabeledPoints]

def test_draw_line_k_relative():
    # --8<-- [start:BlueprintImgDrawLine]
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
    # --8<-- [end:BlueprintImgDrawLine]

def test_draw_line_k_not_relative():
    # --8<-- [start:BlueprintImgDrawLineKNotRelative]
    pa = 2.5 + 3.5j; pb = 0.5 + 4.5j
    axis = Blueprint.make_axis([0,3],[0,5])
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_points([pa, pb], animation=FadeIn )
            self.draw_line( (pa,pb), k=(1, 1.5), k_is_relative=False, animation=Create )
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintImgDrawLineKNotRelative")
    assert result.is_file()
    # --8<-- [end:BlueprintImgDrawLineKNotRelative]


def test_draw_lines():
    # --8<-- [start:BlueprintImgDrawLines]
    import math
    pa = 0 + 0j; radius = 1.5
    parts = 5
    unit = 2*math.pi / parts
    radial_fn = lambda i : math.cos(i*unit) + math.sin(i*unit)*1j
    radial= [ ( pa, radius*radial_fn(i) ) for i in range(parts) ]

    axis = Blueprint.make_axis([-radius,radius],[-radius,radius])
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_point(pa)
            self.draw_lines(radial, k=0.7, animation=FadeIn)  # ty: ignore[invalid-argument-type]
            for l in radial:
                self.draw_line(l, k=0.2, animation=Create, **{'stroke_color': RED})
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintImgDrawLines")
    assert result.is_file()
    # --8<-- [end:BlueprintImgDrawLines]


def test_draw_segment():
    # --8<-- [start:BlueprintImgDrawSegment]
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
    # --8<-- [end:BlueprintImgDrawSegment]

def test_draw_segments():
    # --8<-- [start:BlueprintImgDrawSegments]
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
    # --8<-- [end:BlueprintImgDrawSegments]

def test_draw_vector():
    # --8<-- [start:BlueprintImgDrawVector]
    pa = 2.5 + 3.5j; pb = 0.5 + 4.5j; po = 0 + 0j
    axis = Blueprint.make_axis([0,3],[0,5])
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_point( po )
            self.draw_points([pa, pb], animation=FadeIn )
            vector_style = VectorStyle()
            vector_style.tip_length = 0.4
            vector_style.tip_width = 0.125     
            self.draw_vector( (pa,pb), animation=GrowArrow, **vector_style.to_dict() )
            self.draw_vector( (po,pb), animation=GrowArrow )
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintImgDrawVector")
    assert result.is_file()
    # --8<-- [end:BlueprintImgDrawVector]

def test_draw_labeled_vector():
    # --8<-- [start:BlueprintImgDrawLabeledVector]
    from manim_euclid import VectorStyle, LabelStyle, LabelPosition as LP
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
            label_style.fill_color = ManimColor("#FF0000")
            self.draw_labeled_vector( (pa,pb), r"\vec{v}",
                                      proportion=0.75, position=LP(0.5,80),
                                      animation=FadeIn,
                                      vector_style=vector_style.to_dict(),
                                      label_style=label_style.to_dict()
                                      )
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintImgDrawLabeledVector")
    assert result.is_file()
    # --8<-- [end:BlueprintImgDrawLabeledVector]


def test_draw_polygon():
    # --8<-- [start:BlueprintImgDrawPolygon]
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
    # --8<-- [end:BlueprintImgDrawPolygon]


def test_draw_circle():
    # --8<-- [start:BlueprintImgDrawCircle]
    import math
    c = 2.5 + 2.5j
    t = 0 + 0j
    axis = Blueprint.make_axis([0, 5], [0, 5], length_scale=0.8)
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_points([c, t])
            self.draw_circle( (c, t), animation=Create )
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintImgDrawCircle")
    assert result.is_file()
    # --8<-- [end:BlueprintImgDrawCircle]

def test_draw_circles():
    # --8<-- [start:BlueprintImgDrawCircles]
    import math
    pt = 0+0j; radius = 2
    parts = 5
    unit = 2*math.pi/parts
    center = lambda i : math.cos(i*unit) + math.sin(i*unit)*1j
    circles = [ (radius*center(i), pt) for i in range(parts)]

    axis = Blueprint.make_axis([-radius, radius], [-radius, radius], length_scale=0.8)
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_point(pt)
            self.draw_circles(circles, animation=Create)
            self.wait()

    result = render_manim_scene(lambda: Draw(), "BlueprintImgDrawCircles")
    assert result.is_file()
    # --8<-- [end:BlueprintImgDrawCircles]


def test_draw_compass():
    # --8<-- [start:BlueprintImgDrawCompass]
    c = 0 + 0j; d = 3 + 3j 
    t = 4 + 2j
    axis = Blueprint.make_axis([0,4],[0,3])
    compass_arrow_style = {
        'stroke_color': RED_B,
        'fill_color': BLUE_B
    }
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_points([c, d], FadeIn)            
            self.draw_compass( (c,t), (5,5),   
                animation_time=0.5, 
                # draw the compass arrow at 1/4 the trace (after animation)
                draw_arrow_at_position=0.25, 
                arrow_style=compass_arrow_style
            )
            self.draw_compass( 
                (d,t), (10,10), 
                animation_time=0.5,
                # draw the compass arrow at the end of the trace (after animation)
                draw_arrow_at_position=1, 
            )
            self.draw_point(t, FadeIn)            
    result = render_manim_scene(lambda: Draw(), "BlueprintImgDrawCompass")
    assert result.is_file()
    pass
    # --8<-- [end:BlueprintImgDrawCompass]












#################################################################
# test standalone function
def test_render_manim_scene():
    # --8<-- [start:BlueprintImgTestRenderManimScene]
    from manim_euclid import render_manim_scene, STYLE, Style, styling
    from manim import Square, Transform
    class SquareToCircle(BlueprintImg):
        def construct(self):            
            circle = Circle().scale(0.5)
            circle.set_fill(STYLE.circle.fill_color, opacity=0.5)

            square = Square().scale(0.5)
            square.rotate(PI / 4)

            self.play(Create(square))
            self.play(Transform(square, circle))
    customized_style = Style()
    customized_style.scene.background_color = "#7bffff" # Cyan
    customized_style.circle.fill_color = "#fff45e" # Yellow
    with styling(customized_style):
        result = render_manim_scene(lambda : SquareToCircle(), "BlueprintImgTestRenderManimScene")
    assert result.is_file()
    # --8<-- [end:BlueprintImgTestRenderManimScene]


def test_render_manim_image():
    # --8<-- [start:BlueprintImgRenderManimImage]
    from manim_euclid import render_manim_image, STYLE, Style, styling
    from manim import Square, Transform, config
    class SquareToCircle(BlueprintImg):
        def construct(self):            
            circle = Circle().scale(0.5)
            circle.set_fill(STYLE.circle.fill_color, opacity=0.5)

            square = Square().scale(0.5)
            square.rotate(PI / 4)

            self.play(Create(square))
            self.play(Transform(square, circle))
    customized_style = Style()
    customized_style.scene.background_color = "#7bffff" # Cyan
    customized_style.circle.fill_color = "#fff45e" # Yellow
    with styling(customized_style):
        config.background_color = STYLE.scene.background_color
        result = render_manim_image(lambda : SquareToCircle(), "BlueprintImgRenderManimImage")
    assert result.is_file()
    # --8<-- [end:BlueprintImgRenderManimImage]


