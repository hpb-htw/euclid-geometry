import math

from euclid_geometry import Point, ListPoint
from manim_euclid import BlueprintImg, Blueprint, render_manim_scene, LabelPosition as LP, STYLE, DotStyle

import manim as mn

r""" # Template
>>> from manim_euclid import BlueprintImg, Blueprint, render_manim_image, LabelPosition as LP
>>> import manim as mn

def test_point_constructor():
    a = Point(1, 2); b = Point(1.5 + 1.5j)
    axis = Blueprint.make_axis([0, 2], [0,2])
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            return
            
    result = render_manim_scene(lambda : Draw(), "PointConstructor")
    assert result.is_file()            
"""


def test_point_constructor():
    a = Point(1, 2)
    b = Point(1.5 + 1.5j)
    axis = Blueprint.make_axis([0, 2], [0,2])

    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_labeled_points([
                (a, "A"),
                (b, "B")],
                animation=mn.FadeIn
            )
            self.wait()
            return

    result = render_manim_scene(lambda : Draw(), "PointConstructor")
    assert result.is_file()


def test_polar():
    distance = 2; angle = math.pi / 4
    a = Point.polar(distance,  angle)
    b = Point.polar(distance, -angle)
    c = Point.polar(distance, 0)
    axis = Blueprint.make_axis([0, 2], [-1, 1])

    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_labeled_points([
                (a, "A", None),
                (b, "B", None),
                (c, "C", None)],
                animation=mn.FadeIn
            )
            self.wait()
            return

    result = render_manim_scene(lambda: Draw(), "PointPolar")
    assert result.is_file()

def test_polar_degree():
    distance = 2; angle = 30
    a = Point.polar(distance,  angle)
    b = Point.polar(distance, -angle)
    c = Point.polar(distance, 0)
    axis = Blueprint.make_axis([0, 2], [-1, 1])

    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_labeled_points([
                (a, "A"),
                (b, "B"),
                (c, "C")],
                animation=mn.FadeIn
            )
            self.wait()
            return

    result = render_manim_scene(lambda: Draw(), "PointPolarDegree")
    assert result.is_file()
    
def test_north():
    pO = Point(0,0)
    pA = pO.east(); pAp = pO.east(1).north(1)
    pB = pO.north(); pC = pO.west(); pD = pO.south()
    axis = Blueprint.make_axis([-1, 1], [-1, 1])

    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_polygon( [pA, pB, pC, pD], animation=mn.Create )
            self.draw_points( [pO, pA, pB, pC, pD, pAp], animation=mn.FadeIn)
            self.wait()
            return

    result = render_manim_scene(lambda: Draw(), "PointNorth")
    assert result.is_file()

def test_point_normalize():
    pA = Point(0, 0); pB = Point(4, 3); pC = Point(1, 5)
    pN = pB.normalize()
    pU = pC.normalize_from(pB)
    axis = Blueprint.make_axis([0, 4], [0, 5])

    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_line( (pA,pB), animation=mn.Create )
            self.draw_line( (pB, pC), animation=mn.FadeIn )
            self.draw_segment( (pA, pB), stroke_color=mn.RED_E )
            points = [(pA, "A", LP(dir=90)), (pB, "B", LP(dir=90)), (pC, "C", LP()),
                      (pN, "N", LP(dir=90)), (pU, "U", LP())]
            self.draw_labeled_points(points, animation=mn.FadeIn)
            return
            
    result = render_manim_scene(lambda : Draw(), "PointNormalize")
    assert result.is_file()


def test_orthogonal():
    pA = Point(3, 1); pB = pA.orthogonal(1)
    pO = Point(0, 0); pC = pA.orthogonal()
    axis = Blueprint.make_axis([-1, 3], [0, 3])
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (pO, "O"), (pC, "C")],
                animation=mn.FadeIn
            )
            self.wait()

    result = render_manim_scene(lambda: Draw(), "PointOrthogonal")
    assert result.is_file()

def test_at():
    pO = Point(0, 0); pA = Point(3, 2); pC = Point(0.25, 1); pB = pA.at(pC)
    axis = Blueprint.make_axis([-1, 3], [0, 3])
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_labeled_points([
                (pA, "A"), (pB, "B"), (pC, "C"), (pO, "O")
            ], animation=mn.FadeIn)
            self.draw_segments([
                (pO, pC), (pA,pB)
            ], animation=mn.Create)
            self.wait()
            pass

    result = render_manim_scene(lambda: Draw(), "PointAtEasy")
    assert result.is_file()

def test_at_tkz():
    pO = Point(0, 0); pA = Point(3, 2)
    pB = pA.orthogonal(1); pC = pA + pB
    pT = pB.orthogonal(2); pD = pT.at(pC)
    axis = Blueprint.make_axis([-1, 3], [0, 3])
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_labeled_points([
                (pO, "O"), (pA, "A"), (pB, "B"), (pC, "C"), (pT, "T"), (pD, "D")
            ])
            self.draw_segments([
                (pO, pA), (pA, pB)
            ], animation=mn.Create)
            self.draw_segments([
                (pA, pC), (pC, pD), (pO, pB)
            ], animation=mn.Create)
            self.wait()

    result = render_manim_scene(lambda: Draw(), "PointAt")
    assert result.is_file()

def test_shift_orthogonal_to():
    pA = Point(3, 2); pAp = Point(1, 1)
    pB = pA.shift_orthogonal_to(pAp, 1.5)
    pD = pA.shift_orthogonal_to(pAp, -1.5)
    axis = Blueprint.make_axis([0, 4], [0, 3])
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_labeled_points([
                (pA, 'A'), (pAp, "A'"), (pB, 'B+'), (pD, "D-")
            ], animation=mn.FadeIn)
            self.draw_segments([
                (pA, pAp), (pA,pB), (pA,pD)
            ], animation=mn.Create)
            self.wait()

    result = render_manim_scene(lambda: Draw(), "PointShiftOrthogonalEasy")
    assert result.is_file()

def test_shift_collinear_to():
    pA = Point(3, 2); pC = Point(-1, 1)
    pB = pA.shift_collinear_to(pC, 1.5)
    axis = Blueprint.make_axis([-1, 3], [0, 2])
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_labeled_points([
                (pA, "A"), (pC, "C")
            ])
            self.draw_segment((pA,pC))
            self.draw_segments([
                (pA, pB)
            ],animation=mn.Create, **{"stroke_color":mn.RED_E})
            self.draw_labeled_points([(pB, "B")], animation=mn.FadeIn)
            self.wait()

    result = render_manim_scene(lambda: Draw(), "PointShiftCollinearTo")
    assert result.is_file()

def test_rotate():
    pX = Point(-1, -2)
    others = ListPoint(
        Point(0, 0), Point(1, 0), Point(1, 1), Point(0, 1)
    )
    labels = ["A", "B", "C", "D"]
    rotated_points = pX.rotate(math.pi / 4, others)
    axis = Blueprint.make_axis([-3, 2], [-2, 3])
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_labeled_points([(pX,"X")])
            # show the given points
            origin_points = list(zip(others, labels))
            self.draw_labeled_points(origin_points, animation=mn.FadeIn)
            # next section
            self.show_rotated_points()

        def show_rotated_points(self):
            r_label = [f"{p}'" for p in labels]
            r_p_l = list(zip(rotated_points, r_label))
            dot_option = DotStyle()
            dot_option.fill_color = mn.ManimColor("#FF0000")
            for p in r_p_l:
                self.draw_labeled_points([p], animation=mn.Create, **dot_option.to_dict())


    result = render_manim_scene(lambda: Draw(), "PointRotate")
    assert result.is_file()




















