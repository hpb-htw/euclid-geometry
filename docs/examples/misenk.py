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

class ProcMisenk(BlueprintImg):
    def construct(self):
        self.camera.background_color = STYLE.scene.background_color  # ty: ignore[invalid-assignment]
        self.setup_axis(axis, add_coordinates=False, add_grid=False)

        position = 7*mn.LEFT + 3*mn.UP
        proc = Procedure(
            r"m := \procname{misenk}(A, B)",
            r"\gegeben A, B",
            position,
            5,
            length_scale=0.65
        )
        # title and parameters
        title, param, ext_line = proc.typeset_head()
        self.play(mn.FadeIn(title),
                  mn.FadeIn(param) )
        self.draw_labeled_points([
            (pA, "A", LP(d=90)), (pB, "B", LP(d=90))
        ])
        self.draw_line(lAB)
        self.play( mn.Create(ext_line) )
        
        # step by step drawing
        define_r_text = ([
            r"r \in \realSet; r > \nicefrac{\segment{AB}}{2}",
            r"#(to ensure that $k_1$ and $k_2$",
            r"#intersect at two distinct points.)"
        ], None)
        # No animation for define_r_text => None
        
        def draw_k1():
            self.draw_compass( (pA, pC), d = (-5, -5), animation_time=0.25 )
            self.draw_compass( (pA, pD), d=  (-5, -5), animation_time=0.25 )
        circle_1_text = ([r"k_1 := \procname{kr}(A, r)"], draw_k1)

        def draw_k2():
            self.draw_compass( (pB, pC), d = (5, 5), animation_time=0.25 )
            self.draw_compass( (pB, pD), d = (5, 5), animation_time=0.25 )
        circle_2_text = ([r"k_2 := \procname{kr}(B, r)"], draw_k2)
        
        def draw_intersections():
            self.draw_labeled_point( (pC, "C", LP(d=30)), animation=mn.FadeIn)
            self.draw_labeled_point( (pD, "D", LP(d=30)), animation=mn.FadeIn)
        intersections = ([r"\{C, D\} := k_1 \cap k_2"], draw_intersections)
        
        def draw_misenk():
            self.draw_line(lm, animation=mn.Create)
        misenk_text = ([r"m := CD"], draw_misenk)

        instruction_blocks = [define_r_text, circle_1_text, circle_2_text, intersections, misenk_text]
        
        for (cmds, draw) in instruction_blocks:
            ib = InstructionBlock(cmds)
            ins, extension = proc.typeset_instruction(ib)
            self.play(mn.Succession(
                InstructionBlock.animate_instructions(ins),
                mn.Create(extension, rate_func=mn.linear)
            ))
            if draw is not None: draw()

        qed,mark = proc.typeset_qed()
        self.play(mn.Create(mark,rate_func=mn.linear))
        self.play(mn.FadeIn(qed))

        self.wait()


