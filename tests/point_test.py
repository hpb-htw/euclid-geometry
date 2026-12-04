import math

from euclid_geometry import (Point, Circle, ListPoint, PointError, EPSILON, point)

from manim_euclid import (
    BlueprintImg, Blueprint, render_manim_scene, 
    LabelPosition as LP, 
    STYLE, DotStyle
)

import manim as mn

import pytest

def test_point_constructor():
    # --8<-- [start:PointConstructor]
    from manim_euclid import BlueprintImg, Blueprint, render_manim_image
    a = Point(1, 2)
    b = Point(1.5 + 1.5j)
    axis = Blueprint.make_axis([0, 2], [0,2])
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_labeled_points([
                (a, r"A"),
                (b, "B")],
                animation=mn.FadeIn
            )
            self.wait()            
    result = render_manim_scene(lambda : Draw(), "PointConstructor")
    assert result.is_file()
    # --8<-- [end:PointConstructor]

def test_properties():
    # --8<-- [start:PointProperties]
    from euclid_geometry import Point
    pA = Point(1, 2)
    assert pA.type == 'Point'
    assert abs(pA.real - 1.0) <  EPSILON 
    assert abs(pA.imag - 2.0) < EPSILON
    assert abs(pA.argument - 1.1071487177940904) < EPSILON    
    assert abs(pA.modulus - 2.23606797749979) < EPSILON
    mtx = pA.mtx
    assert str(mtx) == "[[1], [2]]"
    # --8<-- [end:PointProperties]

def test_polar():
    # --8<-- [start:PointPolar]
    distance = 2; angle = math.pi / 4
    a = point.polar(distance,  angle)
    b = point.polar(distance, -angle)
    c = point.polar(distance, 0)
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
    # --8<-- [end:PointPolar]

def test_polar_degree():
    # --8<-- [start:PointPolarDegree]
    distance = 2; angle = 30
    a = point.polar(distance,  angle)
    b = point.polar(distance, -angle)
    c = point.polar(distance, 0)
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
    # --8<-- [end:PointPolarDegree]
    
def test_north():
    # --8<-- [start:PointNorth]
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
    # --8<-- [end:PointNorth]

def test_identity():
    # --8<-- [start:PointIdentity]
    from euclid_geometry import Point
    pA = Point(0.3333333333333, 0.3333333333333)
    pB = Point(1/3, 1/3)
    pA.identity(pB)
    # --8<-- [end:PointIdentity]

def test_normalize_zero_point():
    # --8<-- [start:NormalZeroPoint]
    with pytest.raises(PointError) as e:
        pA = Point(0,0)
        pA.normalize()
    assert "null vector" in str(e)
    # --8<-- [end:NormalZeroPoint]

def test_normalize_from():
    # --8<-- [start:NormalIdenticalPoints]
    with pytest.raises(PointError) as e:
        pA = Point(1, 2); pB = Point(1+1e-33, 2+1e-33)
        pA.normalize_from(pB)
    assert "the two points are identical" in str(e)
    # --8<-- [end:NormalIdenticalPoints]

def test_normalize():
    # --8<-- [start:PointNormalize]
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
    # --8<-- [end:PointNormalize]


def test_orthogonal():
    # --8<-- [start:PointOrthogonal]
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
    # --8<-- [end:PointOrthogonal]

def test_orthogonal_near_origin():
    # --8<-- [start:PointOrthogonalNullVector]
    origin = Point(1e-15, 1e-15)
    with pytest.raises(PointError) as ex:
        origin.orthogonal(1)
    assert "null vector" in str(ex)
    # --8<-- [end:PointOrthogonalNullVector]


# work in progress
def test_at_easy():
    # --8<-- [start:PointAtEasy]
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
    # --8<-- [end:PointAtEasy]

def test_at_tkz():
    # --8<-- [start:PointAt]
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
    # --8<-- [end:PointAt]

def test_shift_orthogonal_to():
    # --8<-- [start:PointShiftOrthogonalEasy]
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
    # --8<-- [end:PointShiftOrthogonalEasy]

@pytest.mark.skip("## IGNORE for now!")
def test_shift_orthogonal_to_tkz():
    # --8<-- [start:PointShiftOrthogonalTkz]
    from euclid_geometry import Point
    from manim_euclid import BlueprintImg, render_manim_image
    pA = Point(3, 2); pa = Point(3, 3)
    pB = Point(7, 3); pb = Point(7, 4)
    cA = Circle(pA, pa); cB = Circle(pB, pB)
    tA = pA.shift_orthogonal_to(pB,  cA.radius)
    tB = pB.shift_orthogonal_to(pA, -cA.radius)
    # --8<-- [end:PointShiftOrthogonalTkz]

def test_shift_collinear_to():
    # --8<-- [start:PointShiftCollinearTo]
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
    # --8<-- [end:PointShiftCollinearTo]

def test_rotation():
    # --8<-- [start:PointRotation]
    pX = Point(-1, -2)
    others = ListPoint(
        Point(0, 0), Point(1, 0), Point(1, 1), Point(0, 1)
    )
    labels = ["A", "B", "C", "D"]
    rotated_points = pX.rotation(math.pi / 4, others)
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


    result = render_manim_scene(lambda: Draw(), "PointRotation")
    assert result.is_file()
    # --8<-- [end:PointRotation]

##########################
# arithmetic

def test_plus():
    # --8<-- [start:plus]
    from euclid_geometry import Point
    pA = Point(-1, 2); pB = Point(1, 3)
    pC = pA + pB                 # Infix Plus operator
    nC = complex(*pC.get())
    assert nC == pytest.approx(0.0 + 5j)
    assert type(pC).__name__ == "Point"
    pD = 1.5 + pA
    nD = complex(*pD.get())
    assert nD == pytest.approx(0.5 + 2.0j)
    assert type(pD).__name__ == "Point"
    # --8<-- [end:plus]

def test_minus():
    # --8<-- [start:minus]
    pA = Point(5,  4)
    pB = Point(2, -1)
    pC = pA - pB                   # Infix Minus operator
    nC = complex(*pC.get())
    assert nC == pytest.approx(3+5j)
    # --8<-- [end:minus]

def test_star():
    # --8<-- [start:star]
    pA = Point(3 , 5); pB = Point(1, 6)
    # complex * complex
    pC = pA * pB                   # Infix Star operator
    assert complex(*pC.get()) == pytest.approx(-27+23j)
    pD = 2*pA
    assert complex(*pD.get()) == pytest.approx(6+10j)
    pE = pA*2
    assert complex(*pE.get()) == pytest.approx(6+10j)
    # --8<-- [end:star]

def test_slash():
    # --8<-- [start:slash]
    pA = Point(2, 3)
    pB = 1/pA
    assert complex(pB) == pytest.approx(0.1538461538 - 0.230769230769j)
    assert complex(pA/2) == pytest.approx(1 + 1.5j)
    # --8<-- [end:slash]

def test_at_sign():
    # --8<-- [start:at]
    pA = Point(-3, 2); pB = (2 + 3j)
    pC = pA @ pB
    assert pC == pytest.approx(0.0)    
    pD = pA @ 2 # implicitly convert 2 to complex
    assert pD == pytest.approx(-6.0)    
    # --8<-- [end:at]

def test_caret():
    # --8<-- [start:caret]
    pA = Point(2, 3); pB = Point(1, 4)
    c = pA ^ pB
    assert c == pytest.approx(5.0)
    d = pB ^ pA
    assert d == pytest.approx(-5)
    # --8<-- [end:caret]










