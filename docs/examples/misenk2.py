from manim_euclid.procedure_scene import ProcedureScene
from manim_euclid import (
    Blueprint, BlueprintImg, LabelPosition as LP,
    InstructionBlock, Procedure, 
    STYLE
)
from euclid_geometry.intersection import (
    intersection_cc, intersection_ll
)
from euclid_geometry import (
    Point, Line, 
    Circle, circle
)

import manim as mn


pA = Point(1, 2)
pB = Point(5.5, 4)
lAB = Line(pA, pB)
radius = lAB.length / 2 + 1
k1 = Circle(*circle.through(pA, radius))
k2 = Circle(*circle.through(pB, radius))
pC,pD = intersection_cc(k1, k2)
lm = Line(pC, pD)

axis = Blueprint.make_axis(
    [0, 6], [2, 4], 
    length_scale=1,
    to_edge=mn.RIGHT
)

class ProcMisenk2(BlueprintImg, ProcedureScene):    
    def construct(self):
        self.camera.background_color = STYLE.scene.background_color  # ty: ignore[invalid-assignment]
        self.setup_axis(axis, add_coordinates=False, add_grid=False)

        title = r"m := \procname{misenk}(A, B)"
        parameter = r"\gegeben A, B"
        instructions = [
            lambda : self.draw_parameters(),
            r"r \in \realSet; r > \nicefrac{\segment{AB}}{2}",
            r"#(to ensure that $k_1$ and $k_2$",
            r"#intersect at two distinct points.)",
            r"k_1 := \procname{kr}(A, r)",
            self.draw_k1,
            r"k_2 := \procname{kr}(B, r)",
            self.draw_k2,
            r"\{C, D\} := k_1 \cap k_2",
            self.draw_intersections,
            r"m := CD",
            self.draw_misenk,
            r"\qed"
        ]
        self.play_procedure(title, parameter, instructions,
            position=3*mn.UP + 7*mn.LEFT,
            scale=0.6
        )

    def draw_parameters(self):
        self.draw_labeled_points([
            (pA, "A", LP(d=90)), (pB, "B", LP(d=90))
        ])
        self.draw_line(lAB)
    
    def draw_k1(self):
        self.draw_compass( (pA, pC), d = (-5, -5), animation_time=1 )
        self.draw_compass( (pA, pD), d=  (-5, -5), animation_time=1 )

    def draw_k2(self):
        self.draw_compass( (pB, pC), d = (5, 5), animation_time=1 )
        self.draw_compass( (pB, pD), d = (5, 5), animation_time=1 )
    
    def draw_intersections(self):
        self.draw_labeled_point( (pC, "C", LP(d=30)), animation=mn.FadeIn)
        self.draw_labeled_point( (pD, "D", LP(d=30)), animation=mn.FadeIn)

    def draw_misenk(self):
        self.draw_line(lm, animation=mn.Create)