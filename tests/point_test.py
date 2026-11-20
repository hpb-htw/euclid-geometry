import math

from euclid_geometry import Point
from manim_euclid import BlueprintImg, Blueprint, render_manim_scene, LabelPosition as LP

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



























