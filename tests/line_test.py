import math

import pytest

from euclid_geometry import Point, Line
from manim_euclid import Blueprint, BlueprintImg, LabelPosition as LP, render_manim_scene

import manim as mn

def test_r_orthogonal():
    pA = Point(0, 0); pB = Point(2, 0); pC = Point(1, 1)
    lAB = Line(pA, pB)
    pD = lAB.r_orthogonal_at(pC, 0.5)
    pE = lAB.r_orthogonal_at(pC)
    pF = lAB.l_orthogonal_at(pC, -3)

    axis = Blueprint.make_axis([0, 2], [-3, 3])

    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_labeled_points(
                [(pA, "A", LP(dir=90)), (pB, "B", LP(dir=90)), (pC, "C", LP(dir=0,a=mn.DL))]
            )
            self.draw_line((pA, pB))
            emph = {"stroke_color":mn.RED}
            # ratio is 0.5 of the length of AB
            self.draw_segment((pC, pD), animation=mn.Create, **emph)
            self.draw_labeled_point(
                (pD, r"\overline{CD} = 0.5 \overline{AB}", LP(r=0.5,dir=0,a=mn.DL))
            )
            # ratio is default = 1 times length of AB
            self.draw_segment((pC, pE), animation=mn.Create, **emph)
            self.draw_labeled_point(
                (pE, r"\overline{CE} = \overline{AB}", LP(r=0.5,dir=0,a=mn.DL))
            )
            # length is -3
            self.draw_segment((pC, pF), animation=mn.Create, **emph)
            self.draw_labeled_point(
                (pF, r"\overline{CF} =3", LP(r=0.5,dir=0,a=mn.DL))
            )

            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineROrthogonalAt")
    assert result.is_file()

def test_ll_from():
    pA = Point(1, 1); pB = Point(2, 2)
    lAB = Line(pA, pB)
    pC = lAB.north_pa; pD = lAB.south_pa
    lCD = Line(pC, pD)
    lBE = lCD.parallel_from(pB)
    _, pE = lBE.get()
    lCD.is_parallel(lBE)
    axis = Blueprint.make_axis([0, 4], [-1, 2])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_line((pC, pD))
            self.draw_line((pB, pE))
            self.draw_segment((pB, pA))
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (pC, "C"), (pD, "D"), (pE, "E")]
            )
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineLlFrom")
    assert result.is_file()

def test_ortho_from():
    pA = Point(1, 1); pB = Point(3, 2)
    lAB = Line(pA, pB)
    pC = Point(1, 3)
    lCD = lAB.ortho_from(pC)
    pD = lCD.pb
    axis = Blueprint.make_axis([0, 3], [1, 5])

    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_line((pA, pB)); self.draw_line((pC, pD))
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")]
            )
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineOrthoFrom")
    assert result.is_file()

def test_mediator():
    pA = Point(0,0); pB = Point(5, 0)
    lAB = Line(pA, pB)
    pM = lAB.mid
    mediator = lAB.mediator()
    axis = Blueprint.make_axis([0, 5], [-3, 3])

    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_line((pA, pB)); self.draw_segment( mediator.get() )
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (pM, "M")]
            )
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineMediator")
    assert result.is_file()


def test_collinear_at_distance():
    pA = Point(0,0); pB = Point(5, 2)
    lAB = Line(pA, pB)
    ln = lAB.collinear_at_distance(-1)
    pC, pD = ln.get()

    axis = Blueprint.make_axis([0,5],[0,2])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_line((pA, pB)); self.draw_line((pC, pD))
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")]
            )
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineCollinearAtDistance")
    assert result.is_file()

def test_intersect():
    pI = Point(8,6); pA = Point(6,7); pB = Point(2, 9)
    pC = Point(10, 9); pD = Point(4, 0)
    lAB = Line(pA, pB); lCD = Line(pC, pD)
    calIntersection = lAB.intersect(lCD)
    pI.identity(calIntersection)
    axis = Blueprint.make_axis([0, 10],[0, 10], length_scale=0.75)
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_line((pA, pB), k=0.65); self.draw_line((pC, pD),k=0.1)
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B")]
            )
            self.draw_labeled_points(
                [(pC, "C"), (pD, "D")]
            )
            self.draw_labeled_points(
                [(pI, "I")]
            )
            self.draw_point(calIntersection)  # ty: ignore[invalid-argument-type]
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineIntersect")
    assert result.is_file()

def test_equidistant_with():
    from euclid_geometry import Point, Line
    pA = Point(0,0); pB = Point(4, 1); pC = Point(0, 3); pD = Point(4, 2)
    lAB = Line(pA, pB); lCD = Line(pC, pD)
    b1,b2 = lAB.equidistant_with(lCD)
    pI = lAB.intersect(lCD)
    pE = b1.report(3, pI); pF = b1.report(-3, pI)
    pG = b2.report(3, pI); pH = b2.report(-3, pI)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    import manim as mn
    axis = Blueprint.make_axis([0, 6],[0,3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_line((pA, pB), k=(0,1.1) ); self.draw_line((pC, pD), k=(0,1.1) )
            self.draw_line((pE, pF), k=0.1, stroke_color=mn.RED)
            self.draw_line((pG, pH), k=0, stroke_color=mn.RED_B)
            self.draw_labeled_points(
                [(pI, "I"), (pA, "A"), 
                (pB, "B"), (pC, "C"), 
                (pD, "D")]  # ty: ignore[invalid-argument-type]
            )
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineEquidistantWith.png")
    assert result.is_file()

def test_circle():
    from euclid_geometry import Point, Line
    pA = Point(0,0); pB = Point(1,1)
    lAB = Line(pA, pB)
    cAB = lAB.circle(); cBA = lAB.circle(swap=True)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0,1],[0,1])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_circle( (cAB.pC, cAB.pT) )
            self.draw_circle( (cBA.pC, cBA.pT) )
            self.draw_line((pA, pB))
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineCircle")
    assert result.exists()

def test_diameter():
    pA = Point(0,0); pB = Point(1,1)
    lAB = Line(pA, pB)
    circle = lAB.diameter()
    axis = Blueprint.make_axis([0,1],[0,1])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_circle( (circle.pC, circle.pT) )
            self.draw_points( [pA, pB, lAB.mid] )
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineDiameter")
    assert result.is_file()

def test_equilateral():
    from euclid_geometry import Point, Line
    pA = Point(0, 2); pB = Point(3, 1)
    lAB = Line(pA, pB)
    pC = lAB.equilateral().pC
    pD = lAB.equilateral(swap=True).pC
    axis = Blueprint.make_axis([0, 3],[-1, 4])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_polygon( [pA, pD, pB, pC] )
            self.draw_segment((pA, pB))
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")]
            )
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineEquilateral")
    assert result.is_file()

@pytest.mark.skip(reason="not now")
def test_isosceles():
    pA = Point(1,2); pB = Point(3,1)
    lAB = Line(pA, pB)
    tABC = lAB.isosceles(4)
    axis = Blueprint.make_axis([1,3],[1,4])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_polygon([pA, pB, tABC.pC])
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (tABC.pC, "C")]
            )
    result = render_manim_scene(lambda: Draw(), "LineIsosceles")
    assert result.is_file()

@pytest.mark.skip(reason="not now")
def test_school():
    pA = Point(0,0); pB = Point(4,0)
    lAB = Line(pA, pB)
    tABC = lAB.school()
    axis = Blueprint.make_axis([0,4],[0,3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_polygon( [pA, pB, tABC.pC] )
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (tABC.pC, "C")]
            )
    result = render_manim_scene(lambda: Draw(), "LineSchool")
    assert result.is_file()

@pytest.mark.skip(reason="not now")
def test_half():
    pA = Point(0,0); pB = Point(4,0)
    lAB = Line(pA, pB)
    tABC = lAB.half()

    axis = Blueprint.make_axis([0,4],[0,3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_polygon([pA, pB, tABC.pC])
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (tABC.pC, "C")]
            )
    result = render_manim_scene(lambda: Draw(), "LineHalf")
    assert result.is_file()

@pytest.mark.skip(reason="not now")
def test_two_angles():
    pA = Point(0,0); pB = Point(4,0)
    lAB = Line(pA, pB)
    tABC = lAB.two_angles(math.pi/6, 2*math.pi/5)
    axis = Blueprint.make_axis([0,4],[0,3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_polygon([pA, pB, tABC.pC])
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (tABC.pC, "C")]
            )
    result = render_manim_scene(lambda: Draw(), "LineTwoAngles")
    assert result.is_file()

@pytest.mark.skip(reason="not now")
def test_s_x_s():
    pA = Point(0,0); pB = Point(5,0)
    lAB = Line(pA, pB)
    tABC = lAB.s_x_s(3, 4)
    axis = Blueprint.make_axis([0,5],[0,4])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_polygon([pA, pB, tABC.pC])
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (tABC.pC, "C")]
            )
    result = render_manim_scene(lambda: Draw(), "LineSXS")
    assert result.is_file()

@pytest.mark.skip(reason="not now")
def test_s_a_x():
    pA = Point(0,0); pB = Point(5,0)
    lAB = Line(pA, pB)
    tABC = lAB.s_a_x(3, math.pi/3)

    axis = Blueprint.make_axis([0,5],[0,3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_polygon([pA, pB, tABC.pC])
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (tABC.pC, "C")]
            )
    result = render_manim_scene(lambda: Draw(), "LineSAX")
    assert result.exists()

##### part 2

@pytest.mark.skip(reason="not now")
def test_x_a_s():
    from euclid_geometry import Point, Line
    pA = Point(0,0); pB = Point(5,0)
    lAB = Line(pA, pB)
    tABC = lAB.x_a_s(3, math.pi/3)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0,5],[0,3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_polygon([pA, pB, tABC.pC])
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (tABC.pC, "C")]
            )
    result = render_manim_scene(lambda: Draw(), "LineXAS")
    assert result.exists()

@pytest.mark.skip(reason="not now")
def test_s_X_a():
    from euclid_geometry import Point, Line
    pA = Point(1, 2); pB = Point(3, 4)
    lAB = Line(pA, pB)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0, 2],[0, 3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
    result = render_manim_scene(lambda: Draw(), "")
    assert result.exists()

@pytest.mark.skip(reason="not now")
def test_a_X_s():
    from euclid_geometry import Point, Line
    pA = Point(1, 2); pB = Point(3, 4)
    lAB = Line(pA, pB)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0, 2],[0, 3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
    result = render_manim_scene(lambda: Draw(), "")
    assert result.exists()

@pytest.mark.skip(reason="not now")
def test_gold():
    from euclid_geometry import Point, Line
    pA = Point(1, 2); pB = Point(3, 4)
    lAB = Line(pA, pB)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0, 2], [0, 3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
    result = render_manim_scene(lambda: Draw(), "")
    assert result.exists()

@pytest.mark.skip(reason="not now")
def test_golden():
    from euclid_geometry import Point, Line
    pA = Point(1, 2); pB = Point(3, 4)
    lAB = Line(pA, pB)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0, 2], [0, 3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
    result = render_manim_scene(lambda: Draw(), "")
    assert result.exists()

@pytest.mark.skip(reason="not now")
def test_golden_gnomon():
    from euclid_geometry import Point, Line
    pA = Point(1, 2); pB = Point(3, 4)
    lAB = Line(pA, pB)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0, 2], [0, 3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
    result = render_manim_scene(lambda: Draw(), "")
    assert result.exists()

@pytest.mark.skip(reason="not now")
def test_pythagoras():
    from euclid_geometry import Point, Line
    pA = Point(0, 1); pB = Point(2, 3)
    lAB = Line(pA, pB)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0, 2], [0, 3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
    result = render_manim_scene(lambda: Draw(), "")
    assert result.exists()

@pytest.mark.skip(reason="not now")
def test_square():
    from euclid_geometry import Point, Line
    pA = Point(0, 1); pB = Point(2, 3)
    lAB = Line(pA, pB)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0, 2], [0, 3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
    result = render_manim_scene(lambda: Draw(), "")
    assert result.exists()

@pytest.mark.skip(reason="not now")
def test_projection():
    from euclid_geometry import Point, Line
    pA = Point(0, 1); pB = Point(2, 3)
    lAB = Line(pA, pB)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0, 2], [0, 3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
    result = render_manim_scene(lambda: Draw(), "")
    assert result.exists()

@pytest.mark.skip(reason="not now")
def test_projection_ll():
    from euclid_geometry import Point, Line
    pA = Point(0, 1); pB = Point(2, 3)
    lAB = Line(pA, pB)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0, 2], [0, 3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
    result = render_manim_scene(lambda: Draw(), "")
    assert result.exists()

@pytest.mark.skip(reason="not now")
def test_affinity():
    from euclid_geometry import Point, Line
    pA = Point(0, 1); pB = Point(2, 3)
    lAB = Line(pA, pB)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0, 2], [0, 3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
    result = render_manim_scene(lambda: Draw(), "")
    assert result.exists()

@pytest.mark.skip(reason="not now")
def test_translation():
    from euclid_geometry import Point, Line
    pA = Point(0, 1); pB = Point(2, 3)
    lAB = Line(pA, pB)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0, 2], [0, 3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
    result = render_manim_scene(lambda: Draw(), "")
    assert result.exists()

@pytest.mark.skip(reason="not now")
def test_reflection():
    from euclid_geometry import Point, Line
    pA = Point(0, 1); pB = Point(2, 3)
    lAB = Line(pA, pB)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0, 2], [0, 3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
    result = render_manim_scene(lambda: Draw(), "")
    assert result.exists()



