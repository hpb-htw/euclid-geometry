from operator import le
import math

import pytest

from euclid_geometry import TAU, Point, Line, EPSILON
from manim_euclid import Blueprint, BlueprintImg, LabelPosition as LP, render_manim_scene

import manim as mn

def test_constructor():
    # --8<-- [start:LineConstructor]
    from euclid_geometry import Point, Line
    from manim_euclid import (Blueprint, BlueprintImg, render_manim_scene, LabelPosition as LP)
    pa = Point(1, 1); pb = Point(4, 3)
    lAB = Line(pa, pb)
    pM = lAB.mid                # Midpoint
    pw = lAB.west               # west point
    pe = lAB.east               # east point
    pn = lAB.north_pa           # north of pa
    ps = lAB.south_pb           # south of pb
    slope = lAB.slope           # slope
    length = lAB.length          # length of segment [ab]
    axis = Blueprint.make_axis([-3, 8],[-3,7])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_line((pa, pb))
            self.draw_labeled_points(
                [(pa,"a", LP(dir=0)), (pb, "b", LP(dir=0)), (pM, r"\text{mid}", LP(dir=0)),
                (pe, r"\text{east}", LP(dir=0)), (pw, r"\text{west}", LP(dir=0))
                ]
            )
            self.draw_labeled_points(
                [(pn, r"\text{north\_pa}"), (ps, r"\text{south\_pb}")]
            )
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineConstructor")
    assert result.exists()
    # --8<-- [end:LineConstructor]

def test_distance():
    # --8<-- [start:LineDistance]
    pa = Point(0,0); pb = Point(4, 3)
    pc = Point(1, 5)
    lab = Line(pa, pb)
    d = lab.distance(pc)
    assert d == pytest.approx(3.4)
    ph = lab.projection(pc)

    axis = Blueprint.make_axis([0, 4],[0, 5])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_labeled_points([
                (pa, "A", LP(dir=90)), (pb, "B",LP(dir=90)), (pc, "C")
            ])
            self.draw_labeled_point((ph, "H", LP(r=0.5,dir=80)))
            self.draw_lines([
                lab, (pc, ph)
            ])
            d = self.bp.map_point(ph)
            self.add_tex_label(d, f"CH = {d}", LP(r=2,dir=90))
            self.add_tex_label(d, f"AB = {lab.length}", LP(r=1,dir=-90))
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineDistance")
    assert result.exists()
    pass
    # --8<-- [end:LineDistance]

def test_side_line():
    # --8<-- [start:LineSideLine]
    from euclid_geometry import Point, Line
    from manim_euclid import (Blueprint, BlueprintImg, render_manim_scene, LabelPosition as LP)
    pA = Point(2,1); pB = Point(4, 3)
    lAB = Line(pA, pB)
    pointOn = Point(3, 2); point_left = Point(2,4); point_right = Point(4,1.5)
    lAB.side_line(pointOn)
    lAB.side_line(point_left)
    lAB.side_line(point_right)
    axis = Blueprint.make_axis([0, 5], [0, 5])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_line((pA, pB))
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (pointOn, r"0\; \text{on}"),
                (point_left, r"1\; \text{left}")]
            )
            self.draw_labeled_points(
                [(point_right, r"-1\; \text{right}", LP(r=1))]
            )
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineSideLine")
    assert result.exists()
    # --8<-- [end:LineSideLine]


def test_position():
    # --8<-- [start:RelationPointLinePosition]
    from euclid_geometry import Point, Line
    from euclid_geometry import PointPosition
    pA = Point(-1, -1); pB = Point(2, 2)
    lAB = Line(pA, pB)
    pO = Point(1.5, 1.5)
    assert lAB.position(pO) == PointPosition.ON
    pG = Point(0, 1)
    assert lAB.position(pG) == PointPosition.OUT
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([-1, 2], [-1, 2])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_line((pA, pB))
            self.draw_labeled_points(
                [(pO, "O"), (pG, "G")]
            )
            self.wait()
    result = render_manim_scene(lambda: Draw(), "RelationPointLinePosition")
    assert result.exists()
    # --8<-- [end:RelationPointLinePosition]

def test_position_segment():
    # --8<-- [start:RelationPointPositionSegment]
    from euclid_geometry import Point, Line
    from euclid_geometry import PointPosition
    pA = Point(-1, 0); pB = Point(2, 2)
    lAB = Line(pA, pB)
    pC = Point(0.5, 1)
    assert lAB.position_segment(pC) == PointPosition.ON
    pD = pA.shift_collinear_to(pB, -0.75)
    assert lAB.position_segment(pD) == PointPosition.OUT
    pE = pA.shift_orthogonal_to(pB, 1)
    assert lAB.position_segment(pE) == PointPosition.OUT
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene, STYLE
    import manim as mn
    axis = Blueprint.make_axis([-1, 2], [-1, 2])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_line(lAB.get(), k=0.5)
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (pC, "C"), (pE, "E")]
            )
            self.draw_point(pD)
            dD = self.bp.map_point(pD)
            labelD = mn.MathTex(r"D \in (AB)", **STYLE.label.to_dict())
            labelD.align_to(dD, mn.RIGHT*1.5 + mn.DOWN)
            labelD2 = mn.MathTex(r"D \not\in [AB]", **STYLE.label.to_dict())
            labelD2.move_to(dD.get_center() + mn.LEFT + mn.DOWN*.5 )
            self.add(labelD)
            self.add(labelD2)
            self.wait()
    result = render_manim_scene(lambda: Draw(), "RelationPointPositionSegment")
    assert result.exists()
    # --8<-- [end:RelationPointPositionSegment]


def test_where_on_line():
    # --8<-- [start:LineWhereOnLine]
    from euclid_geometry import Point, Line, PointLineRelation
    pA = Point(5, 6); pB = Point(11,3)
    lAB = Line(pA, pB)
    pC = Point(9, 4); pD = Point(3, 7); pE = Point(13, 2); pF = Point(4,3)
    assert lAB.where_on_line(pC) == PointLineRelation.BETWEEN
    assert lAB.where_on_line(pD) == PointLineRelation.BEFORE
    assert lAB.where_on_line(pE) == PointLineRelation.AFTER
    assert lAB.where_on_line(pF) is None
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([2, 13], [1,8])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_line((pA, pB))
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (pC, "C"), (pD, "D"), (pE, "E"), (pF, "F")]
            )
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineWhereOnLine")
    assert result.exists()
    # --8<-- [end:LineWhereOnLine]

def test_is_parallel():
    # --8<-- [start:LineIsParallel]
    from euclid_geometry import Point, Line
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    pA = Point(0, 0); pB = Point(4, 2)
    lAB = Line(pA, pB)
    pC = Point(1, 2); pD = Point(5, 4)
    lCD = Line(pC, pD)
    assert lAB.is_parallel(lCD)
    axis = Blueprint.make_axis([0, 5], [0, 4])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_line((pA, pB)); self.draw_line((pC, pD))
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")]
            )
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineIsParallel")
    assert result.exists()
    # --8<-- [end:LineIsParallel]

def test_is_orthogonal():
    # --8<-- [start:LineIsOrthogonal]
    from euclid_geometry import Point, Line
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    import math
    pA = Point(0, 0); pB = Point(0, 4)
    lAB = Line(pA, pB)
    pC = Point(5, 4)
    lBC = Line(pB, pC)
    assert lAB.is_orthogonal(lBC)
    pCenter = Point(2.5, 0); angle = -math.pi / 6
    lABp = Line( *pCenter.rotation(angle, lAB) )
    lBCp = Line( *pCenter.rotation(angle, lBC) )
    assert lABp.is_orthogonal(lBCp)
    axis = Blueprint.make_axis([0, 5], [0, 4])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_line((pA, pB)); self.draw_line((pC, pB)); self.draw_line((pA, pC))
            self.draw_labeled_points(
                [(pA, "A"), (pC, "C")]
            )
            self.draw_labeled_points(
                [(pB, "B"), (pCenter, r"\text{r.Center}")]
            )
            self.draw_line(lABp.get())
            self.draw_line(lBCp.get())
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineIsOrthogonal")
    assert result.exists()
    # --8<-- [end:LineIsOrthogonal]

def test_is_equidistant():
    # --8<-- [start:LineIsEquidistant]
    from euclid_geometry import Point, Line
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene, LabelPosition as LP
    pa = Point(0,0)
    pb = Point(0, 4)
    pc = Point(4, 4)
    lAC = Line(pa, pc)
    assert lAC.is_equidistant(pb)
    axis = Blueprint.make_axis([0,4],[0,4])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_labeled_points([
                (pa, "A", LP(dir=-45)), (pb, "B"), (pc, "C", LP(dir=-45))
            ])
            self.draw_lines([
                lAC, (pa, pb), (pc, pb)
            ])
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineIsEquidistant")
    assert result.is_file()
    pass
    # --8<-- [end:LineIsEquidistant]


def test_relation():
    # --8<-- [start:RelationLineLinePosition]
    from euclid_geometry import Point, Line
    from euclid_geometry import LineRelation
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    pA = Point(0, 0); pB = Point(3, 2)
    lAB = Line(pA, pB)
    pC = Point(0, 1); pD = Point(2, 2)
    lCD = Line(pC, pD)
    assert lAB.relation(lCD) == LineRelation.INTERSECT
    pE = Point(0,-1); pF = Point(3,1)
    lEF = Line(pE, pF)
    assert lAB.relation(lEF) == LineRelation.PARALLEL
    pG = Point(1, 2/3); pH = Point(2, 1 + 1/3)
    lGH = Line(pG, pH)
    assert lAB.relation(lGH) == LineRelation.IDENTICAL
    axis = Blueprint.make_axis([0, 3], [0, 2])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            _pp = LP(dir=-90)
            self.draw_line(lAB.get())
            self.draw_line(lCD.get())
            self.draw_line(lEF.get())
            self.draw_line(lGH.get(), **{"stroke_color":"#FF0000"})
            self.draw_labeled_points(
                [(pA, "A", _pp), (pB, "B", _pp), (pC, "C", _pp), 
                (pD, "D", _pp), (pE, "E", _pp), (pF, "F", _pp), 
                (pG, "G", _pp), (pH, "H", _pp)]
            )
            self.wait()
    result = render_manim_scene(lambda: Draw(), "RelationLineLinePosition")
    assert result.exists()
    # --8<-- [end:RelationLineLinePosition]

def test_report():
    # --8<-- [start:LineReport]
    from euclid_geometry import Line, Point
    pA = Point(0, 0); pB = Point(4, 3)
    lAB =  Line(pA, pB)
    pM = Point(0, 2)
    pN = lAB.report(2.5, pM)
    pO = lAB.report(2.5)
    pP = lAB.report(-lAB.length/3, pM)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([-1, 4],[0, 4])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            _pp = LP(dir=90)
            self.draw_line((pA, pB)); self.draw_line((pP, pN))
            self.draw_labeled_points([
                (pA, "A", _pp), (pB, "B", _pp), (pM, "M", _pp), 
                (pN, "N", _pp), (pP, "P", _pp), (pO, "O", _pp)
            ])
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineReport")
    assert result.exists()
    # --8<-- [end:LineReport]

def test_barycenter():
    # --8<-- [start:LineBarycenter]
    from euclid_geometry import Point, Line
    pA = Point(0, -1); pB = Point(4, 2)
    lAB = Line(pA, pB)
    pG = lAB.barycenter(1, 2)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0, 4], [-1, 2])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            _pp = LP(dir=90)
            self.draw_line((pA, pB))
            self.draw_labeled_points( [
                (pA, "A", _pp), (pB, "B", _pp), (pG, "G", _pp)
            ] )
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineBarycenter")
    assert result.exists()
    # --8<-- [end:LineBarycenter]

def test_point():
    # --8<-- [start:LinePoint]
    from euclid_geometry import Point, Line
    pA = Point(-1, -1); pB = Point(1, 1)
    lAB = Line(pA, pB)
    pI = lAB.point(0.75); pJ = lAB.point(1.25)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([-1,2], [-1, 2])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            _pp = LP(dir=160)
            self.draw_line((pA, pB), k=0.4)
            self.draw_labeled_points([
                (pA, "A", _pp), (pB, "B", _pp), 
                (pI, "I", _pp), (pJ, "J", _pp)
            ])
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LinePoint")
    assert result.exists()
    # --8<-- [end:LinePoint]

def test_harmonic_int():
    # --8<-- [start:LineHarmonicInt]
    from euclid_geometry import Point, Line
    pA = Point(0,0); pB = Point(6,0)
    lAB = Line(pA, pB)
    pD = Point(8, 0)
    pC = lAB.harmonic_int(pD)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0, 8], [0,1])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_line((pA,pB), k=(0.2,0.6))
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")]
            )
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineHarmonicInt")
    assert result.exists()
     # --8<-- [end:LineHarmonicInt]

def test_harmonic_ext():
    # --8<-- [start:LineHarmonicExt]
    from euclid_geometry import Point, Line
    pA = Point(0,0); pB = Point(6,0)
    lAB = Line(pA, pB)
    pD = Point(5, 0)
    pC = lAB.harmonic_ext(pD)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0, 8], [0,1])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_line((pA,pB), k=(0.2,0.6))
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")]
            )
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineHarmonicExt")
    assert result.exists()
    # --8<-- [end:LineHarmonicExt]

def test_harmonic_both():
    # --8<-- [start:LineHarmonicBoth]
    from euclid_geometry import Point, Line
    pA = Point(0,0); pB = Point(6,0)
    lAB = Line(pA, pB)
    pC, pD = lAB.harmonic_both(5)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0, 8], [0,1])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_line((pA,pB), k=(0.2,0.6))
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")]
            )
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineHarmonicBoth")
    assert result.exists()
    # --8<-- [end:LineHarmonicBoth]

def test_gold_ratio():
    # --8<-- [start:LineGoldRatio]
    from euclid_geometry import Point, Line
    pA = Point(0,0); pB = Point(6,0)
    lAB = Line(pA, pB)
    pC = lAB.gold_ratio()
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0, 6], [0,1])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_line((pA,pB))
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (pC, "C")]
            )
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineGoldRatio")
    assert result.exists()
    # --8<-- [end:LineGoldRatio]

def test_normalize():
    # --8<-- [start:LineNormalize]
    from euclid_geometry import Point, Line, TAU
    pA = Point(1, 1)
    pB = Point(5, 4)
    lAB = Line(pA, pB)
    pC = lAB.normalize(); pD = lAB.normalize_inv()
    parts = 16; roundsAboutA = []; roundsAboutB = []
    for i in range(parts):
        angle = (i+1) * TAU/parts
        roundsAboutA.append( pA.rotation(angle, pC) )
        roundsAboutB.append( pB.rotation(angle, pD) )
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0, 5], [0, 4])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_line((pA, pB))
            self.draw_points(roundsAboutA); self.draw_points(roundsAboutB)  # ty: ignore[invalid-argument-type]
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (pC, "C"), (pD, "D")]
            )
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineNormalize")
    assert result.exists()
    # --8<-- [end:LineNormalize]


def test_r_collinear_at():
    # --8<-- [start:LineRCollinear]
    from euclid_geometry import Point, Line
    pA = Point(0,0); pB = Point(4, 0); pC = Point(1, 3)
    lAB = Line(pA, pB)
    pD = lAB.r_collinear_at(pC, 0.5)
    pE = lAB.r_collinear_at(pC)
    pF = lAB.l_collinear_at(pC, -3)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([-2, 4], [0, 3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_line((pA, pB))
            self.draw_line((pE, pF))
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (pC, "C"), (pD, "D"), (pE, "E"), (pF, "F")]
            )
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineRCollinear")
    assert result.exists()
    # --8<-- [end:LineRCollinear]




def test_r_orthogonal_at():
    # --8<-- [start:LineROrthogonalAt]
    pA = Point(0, 0); pB = Point(2, 0); pC = Point(1, 1)
    lAB = Line(pA, pB)
    pD = lAB.r_orthogonal_at(pC, 0.5)
    pE = lAB.r_orthogonal_at(pC)
    pF = lAB.l_orthogonal_at(pC, -3)

    axis = Blueprint.make_axis([0, 2], [-3, 3])

    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_labeled_points([
                (pA, "A", LP(dir=90)), (pB, "B", LP(dir=90)), (pC, "C", LP(dir=0))
            ])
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
    # --8<-- [end:LineROrthogonalAt]


def test_ll_from():
    # --8<-- [start:LineLlFrom]
    pA = Point(1, 1); pB = Point(2, 2)
    lAB = Line(pA, pB)
    pC = lAB.north_pa; pD = lAB.south_pa
    lCD = Line(pC, pD)
    lBE = lCD.parallel_from(pB)
    _, pE = lBE.get()
    assert lCD.is_parallel(lBE)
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
    # --8<-- [end:LineLlFrom]


def test_ortho_from():
    # --8<-- [start:LineOrthoFrom]
    pA = Point(1, 1); pB = Point(3, 2)
    lAB = Line(pA, pB)
    pC = Point(1, 3)
    lCD = lAB.ortho_from(pC)
    pD = lCD.pb
    assert lAB.is_orthogonal(lCD)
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
    # --8<-- [end:LineOrthoFrom]


def test_mediator():
    # --8<-- [start:LineMediator]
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
    # --8<-- [end:LineMediator]


def test_collinear_at_distance():
    # --8<-- [start:LineCollinearAtDistance]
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
    # --8<-- [end:LineCollinearAtDistance]

def test_intersect():
    # --8<-- [start:LineIntersect]
    pI = Point(8,6); pA = Point(6,7); pB = Point(2, 9)
    pC = Point(10, 9); pD = Point(4, 0)
    lAB = Line(pA, pB); lCD = Line(pC, pD)
    calIntersection = lAB.intersect(lCD)
    assert pI.identity(calIntersection)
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
            if calIntersection is not None:
                self.draw_point(calIntersection)
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineIntersect")
    assert result.is_file()
    # --8<-- [end:LineIntersect]

def test_equidistant_with():
    # --8<-- [start:LineEquidistantWith]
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
    # --8<-- [end:LineEquidistantWith]

def test_circle():
    # --8<-- [start:LineCircle]
    from euclid_geometry import Point, Line
    pA = Point(0,0); pB = Point(1,1)
    lAB = Line(pA, pB)
    cAB = lAB.circle(); cBA = lAB.circle(swap=True)
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0,1],[0,1])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_circle( (cAB.pc, cAB.pt) )
            self.draw_circle( (cBA.pc, cBA.pt) )
            self.draw_line((pA, pB))
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineCircle")
    assert result.exists()
    # --8<-- [end:LineCircle]

def test_diameter():
    # --8<-- [start:LineDiameter]
    pA = Point(0,0); pB = Point(1,1)
    lAB = Line(pA, pB)
    circle = lAB.diameter()
    axis = Blueprint.make_axis([0,1],[0,1])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_circle( (circle.pc, circle.pt) )
            self.draw_points( [pA, pB, lAB.mid] )
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineDiameter")
    assert result.is_file()
    # --8<-- [end:LineDiameter]

def test_equilateral():
    # --8<-- [start:LineEquilateral]
    from euclid_geometry import Point, Line
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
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
    # --8<-- [end:LineEquilateral]

def test_isosceles():
    # --8<-- [start:LineIsosceles]
    from euclid_geometry import Point, Line
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    pA = Point(1,2); pB = Point(3,1)
    lAB = Line(pA, pB)
    tABC = lAB.isosceles(4)
    tABD = lAB.isosceles(4, swap=True)
    pC = tABC.pC; pD = tABD.pC
    axis = Blueprint.make_axis([0,4],[-4,5], length_scale=0.75)
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_polygon([pA, pC, pB, pD])
            self.draw_line(lAB)
            self.draw_labeled_points([
                (pA, "A"), (pB, "B"), 
                (pC, "C"), 
                (pD, "D")
            ])
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineIsosceles")
    assert result.is_file()
    # --8<-- [end:LineIsosceles]


def test_school():
    # --8<-- [start:LineSchool]
    from euclid_geometry import Point, Line
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    pA = Point(0,0); pB = Point(4,0)
    lAB = Line(pA, pB)
    tABC = lAB.school()
    axis = Blueprint.make_axis([0,4],[0,3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_polygon( [pA, pB, tABC.pC] )
            self.draw_labeled_points(
                [(pA, "A", LP(r=0.5,dir=180)), (pB, "B"), (tABC.pC, "C")]
            )
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineSchool")
    assert result.is_file()
    # --8<-- [end:LineSchool]

def test_half():
    # --8<-- [start:LineHalf]
    from euclid_geometry import Point, Line
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    pA = Point(0,0); pB = Point(4,0)
    lAB = Line(pA, pB)
    tABC = lAB.half()
    axis = Blueprint.make_axis([0,4],[0,3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_polygon([pA, pB, tABC.pC])
            self.draw_labeled_points(
                [(pA, "A", LP(dir=-90)), (pB, "B"), (tABC.pC, "C")]
            )
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineHalf")
    assert result.is_file()
    # --8<-- [end:LineHalf]


def test_two_angles():
    # --8<-- [start:LineTwoAngles]
    from euclid_geometry import Point, Line
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    pA = Point(0,0); pB = Point(4,1)
    lAB = Line(pA, pB)
    tABC = lAB.two_angles(math.pi/6, 2*math.pi/5)
    pC = tABC.pC
    tABD = lAB.two_angles(math.pi/6, 2*math.pi/5, swap=True)
    pD = tABD.pC
    assert lAB.is_orthogonal(Line(pC, pD))
    axis = Blueprint.make_axis([0,4],[-2,2])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_polygon([pA, pC, pB, pD])
            self.draw_labeled_points([
                (pA, "A", LP(dir=180,r=0.5)), (pB, "B", LP(dir=0)), 
                (pC, "C"), (pD, "D")
            ])
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineTwoAngles")
    assert result.is_file()
    # --8<-- [end:LineTwoAngles]


def test_s_x_s():
    # --8<-- [start:LineSXS]
    from euclid_geometry import Point, Line
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    pA = Point(0,0); pB = Point(5,0)
    lAB = Line(pA, pB)
    tABC = lAB.s_x_s(3, 4); 
    pC = tABC.pC
    tABD = lAB.s_x_s(3, 4, swap=True)
    pD = tABD.pC
    axis = Blueprint.make_axis([0,5],[-3,3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_polygon([pA, pC, pB, pD])
            self.draw_labeled_points([
                (pA, "A"), (pB, "B"), 
                (pC, "C"), (pD, "D")
            ])
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineSXS")
    assert result.is_file()
    # --8<-- [end:LineSXS]



def test_s_a_x():
    # --8<-- [start:LineSAX]
    from euclid_geometry import Point, Line
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    pA = Point(0,0); pB = Point(5,0)
    lAB = Line(pA, pB)
    tABC = lAB.s_a_x(3, TAU/5)
    pC = tABC.pC
    tABD = lAB.s_a_x(3, TAU / 5, swap=True)
    pD = tABD.pC
    axis = Blueprint.make_axis([0,5],[-3,3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_polygon([pA, pC, pB, pD])
            self.draw_segment((pA, pB))
            self.draw_labeled_points([
                (pA, "A"), (pB, "B"), 
                (pC, "C"), (pD, "D")
            ])
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineSAX")
    assert result.exists()
    # --8<-- [end:LineSAX]

def test_x_a_s():
    # --8<-- [start:LineXAS]
    from euclid_geometry import Point, Line
    pA = Point(0,0); pB = Point(5,0)
    lAB = Line(pA, pB)
    alpha = TAU / 5
    length = 3
    tABC = lAB.x_a_s(length, alpha)
    pC = tABC.pC 
    assert abs(abs(pC - pB) - length) < EPSILON
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0,5],[0,3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_polygon([pA, pB, tABC.pC])
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (tABC.pC, "C")]
            )
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineXAS")
    assert result.exists()
    # --8<-- [end:LineXAS]


def test_s_x_a():
    # --8<-- [start:LineSXA]
    from euclid_geometry import Point, Line
    pA = Point(0, 0); pB = Point(5, 0)
    lAB = Line(pA, pB)
    tABC = lAB.s_x_a(4, math.pi / 5)
    pE = tABC.pC
    tABD = lAB.s_x_a(4, math.pi / 5, swap=True)
    pD = tABD.pC

    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0, 5],[0, 6])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_labeled_points([
                (pA, "A"), (pB, "B"), (pE, "E"), (pD, "D")
            ])
            self.draw_polygon([pA, pB, pD])
            self.draw_segment((pA, pE))
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineSXA")
    assert result.exists()
    # --8<-- [end:LineSXA]


def test_a_x_s():
    # --8<-- [start:LineAXS]
    from euclid_geometry import Point, Line
    pA = Point(0, 0); pB = Point(5, 0)
    lAB = Line(pA, pB)
    alpha = math.pi / 5
    length = 4
    tABC = lAB.a_x_s(length, alpha)
    pC = tABC.pC 
    assert abs(abs(pC - pB) - length) < EPSILON
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0,5],[0,3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_labeled_points(
                [(pA, "A"), (pB, "B"), (tABC.pC, "C")]
            )
            self.draw_polygon([pA, pB, pC])
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineAXS")
    assert result.exists()
    # --8<-- [end:LineAXS]

##################################################
# above this line are done
# below this line are NOT implemented

# tests from here are only template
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
##############################################
# above this line are not finish



# -----------------------
# Transformation
# -----------------------


# below this line are done
##############################################
def test_projection():
    # --8<-- [start:LineProjection]
    from euclid_geometry import Point, Line
    pa = Point(0, 0)
    pb = Point(4, 1)
    pc = Point(2, 5)
    pd = Point(5, 2)
    lab = Line(pa, pb)
    pcp, pdp = lab.projection([pc, pd])
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0, 5], [0, 5])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_labeled_points([
                (pa, "a"), (pb, "b"), (pc, "c"), (pd, "d")
            ])
            self.draw_line(lab, k=(0.2, .4))
            self.draw_line( (pc, pcp) )
            self.draw_labeled_point( (pcp, "c'") )
            self.draw_line( (pd, pdp) )
            self.draw_labeled_point( (pdp, "d'") )
            self.wait()

    result = render_manim_scene(lambda: Draw(), "LineProjection")
    assert result.exists()
    # --8<-- [end:LineProjection]

def test_projection_ll():
    # --8<-- [start:LineProjectionLL]
    from euclid_geometry import Point, Line
    pa = Point(0, 0)
    pb = Point(4, 1)
    pc = Point(-2.5, 3)
    pd = Point(-0.8, -1)
    pm = Point(1, 2)
    pn = Point(3, 2)
    lab = Line(pa, pb)
    lcd = Line(pc, pd)
    pe, pf = lab.projection_ll(lcd, [pm, pn])

    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([-2, 4], [0, 3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_labeled_points([
                (pa, "a"), (pb, "b"), (pc, "c"), (pd, "d"), (pm, "m"), (pn, "n")
            ])
            self.draw_lines([lab, lcd])
            self.draw_line( (pm, pe) ); self.draw_labeled_point((pe, "e"))
            self.draw_line( (pn, pf) ); self.draw_labeled_point((pf, "f"))
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineProjectionLL")
    assert result.exists()
    # --8<-- [end:LineProjectionLL]
    
def test_affinity():
    # --8<-- [start:LineAffinityPoints]
    from euclid_geometry import Point, Line
    pa = Point(0, 0)
    pb = Point(4, 1)
    pc = Point(-1, 3)
    pd = Point(-2, -1)
    pm = Point(1, 2)
    pn = Point(3, 2)
    lab = Line(pa, pb)
    lcd = Line(pc, pd)
    pe, pf = lab.projection_ll(lcd, [pm, pn])
    pg, ph = lab.affinity(lcd, 2, [pm, pn])
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([-2, 4], [-1, 3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            _pp = LP(r=0.5,dir=-90,a=mn.ORIGIN)
            self.draw_labeled_points([
                (pa, "a",_pp), (pb, "b",_pp), (pc, "c"), (pd, "d"),
                (pm, "m"), (pn, "n")
            ])
            self.draw_lines( [lab, lcd] )
            self.draw_lines( [(pm, pe), (pn, pf)] )
            self.draw_labeled_points([ (pe, "e"), (pf, "f") ])
            self.draw_labeled_points([ (pg, "g"),(ph, "h") ])
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineAffinityPoints")
    assert result.exists()
    # --8<-- [end:LineAffinityPoints]



def test_translation():
    # --8<-- [start:LineTranslation]
    from euclid_geometry import Point, Line
    pA = Point(0, 0)
    pB = Point(1, 2)
    pC = Point(-3, 2)
    pD = Point(0, 2)
    lAB = Line(pA, pB)
    pE, pF = lAB.translation([pC, pD])
    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([-3, 1], [0, 4])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            _lp = LP(r=0.5,dir=0)
            self.draw_labeled_points([
                (pA, "A", _lp), (pB, "B",  _lp), (pC, "C", _lp), (pD, "D", _lp)
            ])
            self.draw_line(lAB)
            self.draw_labeled_vector( (pA,pB), r"\vec{u}", position=LP(r=0.5,dir=0) )
            self.draw_vector( (pC,pE) )
            self.draw_labeled_point((pE, "E", _lp))

            self.draw_vector( (pD, pF) )
            self.draw_labeled_point((pF, "F",  _lp))
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineTranslation")
    assert result.exists()
    # --8<-- [end:LineTranslation]


def test_reflection():
    # --8<-- [start:LineReflection]
    from euclid_geometry import Point, Line
    pA = Point(0, 0)
    pB = Point(4, 1)
    pE = Point(0, 2)
    pF = Point(3, 3)
    pG = Point(4, 2)
    lAB = Line(pA, pB)
    tEFG = lAB.reflection( [pE, pF, pG] )

    from manim_euclid import Blueprint, BlueprintImg, render_manim_scene
    axis = Blueprint.make_axis([0, 4], [-2, 3])
    class Draw(BlueprintImg):
        def construct(self):
            self.setup_axis(axis)
            self.draw_line(lAB)
            self.draw_polygon([
                pE, pF, pG
            ])
            self.draw_polygon(tEFG)  # ty: ignore[invalid-argument-type]
            self.wait()
    result = render_manim_scene(lambda: Draw(), "LineReflection")
    assert result.exists()
    # --8<-- [end:LineReflection]



