import math
import pytest

from euclid_geometry import (
    # Point
    Point, 
    # Line
    Line, 
    # Circle
    Circle, LineCircleRelation, CircleRelation, circle,
    position_lc, intersection_lc, PointPosition
    # else
)
from manim_euclid import BlueprintImg, render_manim_scene, Blueprint, LabelPosition as LP, Style, styling

import manim as mn

# Construct a circle
# ##################
def test_constructor():
    # --8<-- [start:CircleConstructor]
    from manim_euclid import Blueprint, BlueprintImg, LabelPosition as LP
    from euclid_geometry import Point
    a = Point(1, 1); b = Point(5, 4)
    cAB = Circle(a, b)
    ps = cAB.south; pw = cAB.west; pc = cAB.opp
    r = cAB.radius
    assert r == pytest.approx(5)
    pr, pt = cAB.ct.ortho_from(b)
    axis = Blueprint.make_axis([-4, 9], [-4, 9], length_scale=0.45)
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_labeled_points([
                (cAB.pc,       r"\texttt{.pc}",     LP(d=90)), 
                (cAB.pt,       r"\texttt{.pt}"), 
                (cAB.north,    r"\texttt{.north}",  LP(d=90)), 
                (cAB.south,    r"\texttt{.south}",  LP(d=-90)), 
                (cAB.west,     r"\texttt{.west}",   LP(d=180,r=0.75)), 
                (cAB.east,     r"\texttt{.east}",   LP(d=0,r=0.75)), 
                (cAB.opp,      r"\texttt{cAB.opp}", LP(d=180+45, r=0.75))
            ]);
            d_center = self.bp.map_point(cAB.pc)
            self.draw_label(
                cAB.pc, f"$r = {cAB.radius}$",
                position=LP(d=0, r=2)
            )
            self.draw_label(
                cAB.pc, f"$a = {cAB.area:.2f}$",
                position=LP(d=-90, r=4)
            )
            self.draw_label(
                cAB.pc, f"$p = {cAB.perimeter:.2f}$",
                position=LP(d=90+45, r=5, x=-2, y=1)
            )
            self.draw_circle((a, b))
            self.draw_segments([
                (a, b), (a, pc)
            ])
            self.draw_line((pr, pt))
            self.wait()

    result = render_manim_scene(lambda: Draw(), "CircleConstructor")
    assert result.is_file()
    # --8<-- [end:CircleConstructor]


def test_through():
    # --8<-- [start:CircleThrough]
    pA = Point(0, 0); pB = Point(2, 1)
    cT = Circle( *circle.through(pA, math.sqrt(5), math.pi / 2) )
    ca = Circle( *circle.diameter(pA, pB) )
    pT = cT.pt
    cb = Circle( *circle.diameter(pA, pT, swap=True) )

    axis = Blueprint.make_axis([-3, 3], [-3,3], length_scale=0.75)
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_circles([
                cT, ca, cb
            ])
            self.wait()

    result = render_manim_scene(lambda: Draw(), "CircleThrough")
    assert result.exists()
    # --8<-- [end:CircleThrough]


# result is a bool
# ################
def test_is_tangent():
    # --8<-- [start:CircleIsTangent]
    from euclid_geometry import Point, Circle
    pA = Point(0, 0); pB = Point(0,2)
    cAB = Circle(pA, pB)
    pC = Point(2, -2); pD = Point(2, 3)
    lCD = Line(pC, pD)
    assert cAB.is_tangent(lCD)

    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([-2,2],[-3, 3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_labeled_points([
                (pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")
            ])
            self.draw_circle(cAB)
            self.draw_line(lCD, k=0.1)
            self.wait()
    result = render_manim_scene(lambda: Draw(), "CircleIsTangent")
    assert result.exists()
    # --8<-- [end:CircleIsTangent]



def test_is_secant():
    # --8<-- [start:CircleIsSecant]
    from euclid_geometry import Point, Circle
    pA = Point(0, 0); pB = Point(0,2)
    cAB = Circle(pA, pB)
    pC = Point(1.8, -2); pD = Point(1.8, 3)
    lCD = Line(pC, pD)
    assert cAB.is_secant(lCD)

    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([-2,2],[-3, 3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_labeled_points([
                (pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")
            ])
            self.draw_circle(cAB)
            self.draw_line(lCD, k=0.1)
            self.wait()
    result = render_manim_scene(lambda: Draw(), "CircleIsSecant")
    assert result.exists()
    # --8<-- [end:CircleIsSecant]



def test_is_disjoin():
    # --8<-- [start:CircleIsDisjoin]
    from euclid_geometry import Point, Circle
    pA = Point(0, 0); pB = Point(0,2)
    cAB = Circle(pA, pB)
    pC = Point(2.2, -2); pD = Point(2.2, 3)
    lCD = Line(pC, pD)
    assert cAB.is_disjoint(lCD)

    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([-2,2],[-3, 3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_labeled_points([
                (pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")
            ])
            self.draw_circle(cAB)
            self.draw_line(lCD, k=0.1)
            self.wait()
    result = render_manim_scene(lambda: Draw(), "CircleIsDisjoin")
    assert result.exists()
    # --8<-- [end:CircleIsDisjoin]



# result is a float
# #################
# Done
def test_power():
    # --8<-- [start:CirclePower]
    from euclid_geometry import Point, Circle
    pO = Point(5, 0)
    pA = Point(0, 0)
    pR = Point(7, 0)
    cOR = Circle(pO, pR)
    pQ = cOR.point(0.15)
    lAQ = Line(pA, pQ)
    _, pP = intersection_lc(lAQ, cOR)    
    lT = cOR.tangent_from(pA)[0]
    pT = lT.pb
    # 
    label_a = cOR.power(pA)
    
    from manim_euclid import (
        Blueprint, BlueprintImg, LabelPosition as LP,
        render_manim_scene
    )
    axis = Blueprint.make_axis([0, 7],[-1, 1]) # anpassen
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_labeled_points([
                (pA, f"A ({label_a:.3f})", LP(d=-90)), 
                (pO, "O"),
                (pP, "P", LP(d=0)), 
                (pQ, "Q"), 
                (pT, "T", LP(d=0)) , 
                (pR, "R")
            ])
            self.draw_circle(cOR)
            self.draw_segments([
                (pA, pO), (pA, pQ), (pA, pT)
            ])

            self.wait()
    result = render_manim_scene(lambda: Draw(), "CirclePower")
    assert result.exists()
    # --8<-- [end:CirclePower]


# result is an Enum
def test_position(): 
    # --8<-- [start:CirclePosition]
    pO = Point(0, 0)
    pA = Point(1, 2)
    cOA = Circle(pO, pA)
    pN = Point(-2, 2)
    pM = Point(1, 0)
    pP = Point(2, 1)
    PCm = cOA.position(pM)
    assert PCm == PointPosition.IN
    PCn = cOA.position(pN)
    assert PCn == PointPosition.OUT
    PCp = cOA.position(pP)
    assert PCp == PointPosition.ON
    #
    axis = Blueprint.make_axis([-2, 2], [-2, 2])
    class Draw(BlueprintImg):
        def construct(self) -> None:
            self.setup_axis(axis)
            self.draw_circle(cOA)
            self.draw_labeled_point(
                (pM, f"{PCm}")
            )
            self.draw_labeled_point(
                (pN, f"{PCn}" )
            )
            self.draw_labeled_point(
                (pP, f"{PCp}")
            )
            self.wait()

    result = render_manim_scene(lambda: Draw(), "CirclePosition")
    assert result.exists()
    # --8<-- [end:CirclePosition]





def test_lines_position_secant():
    # --8<-- [start:CircleTestLinesPositionSecant]
    pA = Point(0, 0)
    pB = Point(3, -2)
    lAB = Line(pA, pB)
    pC = Point(-2, 3)
    pD = Point(3, 1)
    lCD = Line(pC, pD)
    pO = Point(2, 4)
    pX = pO + Point(0, -1)
    cOX = Circle(pO, pX)
    sectors = cOX.lines_position(lAB, lCD)
    assert sectors == (2,)
    axis = Blueprint.make_axis([-3, 3], [-3, 3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_circle(cOX)
            self.draw_labeled_points([
                (pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")
            ])
            self.draw_line(lAB); self.draw_line(lCD)
            self.wait()
    result = render_manim_scene(lambda: Draw(), "CircleTestLinesPositionSecant")
    assert result.exists()
    # --8<-- [end:CircleTestLinesPositionSecant]

def test_lines_position_parallel():
    # --8<-- [start:CircleLinesPositionParallel]
    pA = Point(0, 0)
    pB = Point(4, 0)
    lAB = Line(pA, pB)
    pC = Point(0, 3)
    pD = Point(4, 3)
    lCD = Line(pC, pD)
    pO = Point(2, 1.5)
    pT = pO + Point(0, 1)
    cOT = Circle(pO, pT)
    sectors = cOT.lines_position(lAB, lCD, parallel=True)
    assert sectors == (1,)
    axis = Blueprint.make_axis([-2, 2], [0,4])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_circle(cOT)
            self.draw_line(lCD)
            self.draw_line(lAB)
            self.wait()

    result = render_manim_scene(lambda: Draw(), "CircleLinesPositionParallel")
    assert result.exists()
    # --8<-- [end:CircleLinesPositionParallel]


def test_circle_position():
    # --8<-- [start:CircleCirclePosition]
    from euclid_geometry import Point, Circle
    pA = Point(0, 0)
    pa = Point(3, 0)
    pB = Point(2, 0)
    pb = Point(3, 0)
    cAa = Circle(pA, pa)
    cBb = Circle(pB, pb)
    position = cAa.relation(cBb)
    assert position == CircleRelation.TANGENT_INT
    color = mn.BLUE_E    
    axis = Blueprint.make_axis([-3, 3], [-3, 3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_circle(cAa, **{"stroke_color":color})
            self.wait()
    result = render_manim_scene(lambda: Draw(), "CircleCirclePosition")
    assert result.exists()
    # --8<-- [end:CircleCirclePosition]


#---------------------
# methods return a Point
# ---------------------


def test_get():
    # --8<-- [start:CircleGet]
    pA = Point(1.345, 2.678)
    pB = Point(-1.256, -2.653)
    cAB = Circle(pA, pB)
    a,b = cAB.get()
    assert a == pA
    assert b == pB
    # --8<-- [end:CircleGet]


def test_antipode():
    # --8<-- [start:CircleAntipode]
    from euclid_geometry import Point, Circle
    pA = Point(0, 0)
    pO = Point(2, 1)
    cOA = Circle(pO, pA)
    pB = cOA.antipode(pA)
    assert pB == Point(4, 2)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([-2,2],[-2,2])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_labeled_points([
                (pA, "A"), (pB, "B"), (pO, "O")
            ])
            self.draw_circle(cOA)
            self.wait()
    result = render_manim_scene(lambda: Draw(), "CircleAntipode")
    assert result.exists()
    # --8<-- [end:CircleAntipode]

def test_midarc():
    # --8<-- [start:CircleMidarc]
    from euclid_geometry import Point, Circle
    pA = Point(0, 0)
    pO = Point(2, 1)
    cOA = Circle(pO, pA)
    pB = cOA.point(0.25)
    pM = cOA.midarc(pA, pB)
    assert pM == Point(1.2928932188134523, -1.1213203435596424)
    
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0,4],[-1,3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_labeled_points([
                (pA, "A"), (pB, "B"), (pO, "O"), (pM, "M")
            ])
            self.draw_circle(cOA)
            self.wait()

    result = render_manim_scene(lambda: Draw(), "CircleMidarc")
    assert result.exists()
    # --8<-- [end:CircleMidarc]


def test_point():
    # --8<-- [start:CirclePoint]
    from euclid_geometry import Point, Circle
    pO = Point(0, 0)
    pA = Point(1, 2)
    pE = Point(-1, 2)
    cOA = Circle(pO, pA)
    pB = cOA.point(1 / 6)
    # from A (default)
    pC = cOA.point(0.25)
    pD = cOA.point(0.5)
    pF = cOA.point(1 / 6, pE)
    # from E (custom origin)
    
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([-1, 1],[0, 2])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_labeled_points([
                (pA, "A"), (pB, "B"), (pC, "C"), (pD, "D"), (pE, "E"), (pF, "F"),
                (pO, "O")
            ])
            self.draw_circle(cOA)
            self.wait()
    result = render_manim_scene(lambda: Draw(), "CirclePoint")
    assert result.exists()
    # --8<-- [end:CirclePoint]


def test_internal_similitude():
    # --8<-- [start:CircleInternalSimilitude]
    from euclid_geometry import Point, Circle
    pA = Point(0, 0)
    pa = Point(2, 2)
    pB = Point(5, 2)
    pb = Point(6, 1)
    cAa = Circle(pA, pa)
    cBb = Circle(pB, pb)
    pI = cAa.internal_similitude(cBb)
    assert pI == Point(3.333333333333333,1.3333333333333333)
    lTA1, lTA2 = cAa.tangent_from(pI)
    pA1 = lTA1.pb
    pA2 = lTA2.pb

    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([-3, 6],[-3, 3], length_scale=0.85)
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_labeled_points([
                (pA, "A"), (pB, "B"), (pa, "a"), (pb, "b"),
                (pI, "I"), (pA1, "A_1"), (pA2, "A_2")
            ])
            self.draw_circles([cAa, cBb])
            self.draw_lines([
                (pA1, pI), (pA2, pI)
            ], k=(1, 2))
            self.wait()

    result = render_manim_scene(lambda: Draw(), "CircleInternalSimilitude")
    assert result.exists()
    # --8<-- [end:CircleInternalSimilitude]

def test_external_similitude():
    # --8<-- [start:CircleExternalSimilitude]
    from euclid_geometry import Point, Circle
    pA = Point(0, 0)
    pa = Point(2, 2)
    pB = Point(3, 2)
    pb = Point(3.5, 1)
    cAa = Circle(pA, pa)
    cBb = Circle(pB, pb)
    pI = cAa.external_similitude(cBb)
    assert pI == Point(4.961012293408169,3.307341528938779)
    lTA1, lTA2 = cAa.tangent_from(pI)
    pA1 = lTA1.pb
    pA2 = lTA2.pb

    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([-3, 3],[-3, 3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_labeled_points([
                (pA, "A"), (pa, "a"), (pB, "B"), (pI, "I"),
                (pA1, "A_1"), (pA2, "A_2")
            ])
            self.draw_circles([
                cAa, cBb
            ])
            self.draw_lines([
                (pA1, pI), (pA2, pI)
            ])
            self.wait()
    result = render_manim_scene(lambda: Draw(), "CircleExternalSimilitude")
    assert result.exists()
    # --8<-- [end:CircleExternalSimilitude]


# above this line are done
# work in process
def test_pole():
    # --8<-- [start:CirclePole]
    from euclid_geometry import Point, Circle
    pA = Point(0, 0)
    pB = Point(-1, 2)
    cAB = Circle(pA, pB)
    pC = Point(0, -4)
    pD = Point(5, 0)
    lCD = Line(pC, pD)
    pP = cAB.pole(lCD)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([-3, 6],[-3, 3], length_scale=0.85)
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_labeled_points([
                (pA, "A"), (pB, "B"), (pC, "C", LP(d=90)), (pD, "D", LP(d=90))
            ])
            self.draw_line(lCD)
            self.draw_circle(cAB)
            self.draw_labeled_point( (pP[0], "P") )
            self.wait()

    result = render_manim_scene(lambda: Draw(), "CirclePole")
    assert result.exists()
    # --8<-- [end:CirclePole]


def test_inversion_line():
    # --8<-- [start:CircleInversionLine]
    from euclid_geometry import Point, Circle
    pA = Point(0, 0)
    pB = Point(-1, 2)
    cAB = Circle(pA, pB)
    pC = Point(0, -4)
    pD = Point(5, 0)
    lCD = Line(pC, pD)
    linevertedCD = cAB._inversion(lCD)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([-3, 6],[-3, 3], length_scale=0.85)
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_labeled_points([
                (pA, "A"), (pB, "B"), (pC, "C", LP(d=90)), (pD, "D", LP(d=90))
            ])
            self.draw_line(lCD)
            self.draw_circle(cAB)
            self.draw_line( linevertedCD )
            self.draw_points( linevertedCD.get() )
            self.wait()

    result = render_manim_scene(lambda: Draw(), "CircleInversionLine")
    assert result.exists()
    # --8<-- [end:CircleInversionLine]

def test_radical_center():
    # --8<-- [start:CircleRadicalCenter]
    pA = Point(0, 0)
    pa = pA + Point(1, 0)
    pB = Point(4, 1)
    pb = pB + Point(2, 0)
    pC = Point(2, 6)
    pc = pC + Point(3, 0)
    cAa = Circle(pA, pa)
    cBb = Circle(pB, pb)
    cCc = Circle(pC, pc)
    lrAB = cAa.radical_axis(cBb)
    lrAC = cAa.radical_axis(cCc)
    lrBC = cBb.radical_axis(cCc)
    pw = cAa.radical_center(cBb, cCc)
    px1, py1 = lrAB.get()
    px2, py2 = lrAC.get()
    px3, py3 = lrBC.get()
    pt = cAa.radical_circle(cBb, cCc).pt
    pw1, pt1 = cAa.radical_circle(cBb).get()
    cB = Circle(pB, pB)
    pw2, pt2 = cAa.radical_circle(cB).get()

    axis = Blueprint.make_axis([0, 4], [0, 6], length_scale=0.7)
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_labeled_points([
                (pA, "A"), (pB, "B"), (pC, "C"),
                (pa, "a"), (pb, "b"), (pc, "c")
            ])
            self.draw_circles([
                cAa, cBb, cCc
            ], **{"stroke_color":mn.BLUE})
            self.draw_circle( (pw, pt),   **{"stroke_color": mn.RED} )
            self.draw_circle( (pw1, pt1), **{"stroke_color": mn.ORANGE} )
            self.draw_circle( (pw2, pt2), **{"stroke_color": mn.PURPLE} )
            self.draw_lines([
                (px1, py1), (px2, py2), (px3, py3)
            ], **{"stroke_color": mn.RED})
            self.wait()
    style = Style()
    style.circle.stroke_width = 2
    style.line.stroke_width = 2
    style.dot.radius = 0.025
    with styling(style):
        result = render_manim_scene(lambda: Draw(), "CircleRadicalCenter")
    assert result.exists()
    # --8<-- [end:CircleRadicalCenter]


##########################
# test methods return a Line
# (to be done)


# ------------------------------------
# above this line are done!



# below this line are done!
# ------------------------------------
################
# Functions

# result is an Enum
def test_position_lc():
    # --8<-- [start:CirclePositionLC]
    pA = Point(0, 0)
    pB = Point(4, -2)
    lAB = Line(pA, pB)
    pO = Point(2, 2)
    pX = pO + Point(0, -2)
    cOX = Circle(pO, pX)
    position = position_lc(lAB, cOX)
    assert position == LineCircleRelation.DISJOIN
    axis = Blueprint.make_axis([0, 4], [-3, 4])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_labeled_points([
                (pA, "A"), (pB, "B"), (pO, "O"), (pX, "X")
            ])
            self.draw_line(lAB)
            self.draw_circle(cOX)
            self.wait()

    result = render_manim_scene(lambda: Draw(), "CirclePositionLC")
    assert result.exists()
    # --8<-- [end:CirclePositionLC]


# ------------------------------------
# above this line are done!