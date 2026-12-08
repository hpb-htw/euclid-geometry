from manim_euclid import (
    Blueprint, InstructionBoard, ConditionalInstruction, 
    STYLE,
    render_manim_image, render_manim_scene, BlueprintImg
)

import manim as mn


def test_misenk():
    axis = Blueprint.make_axis(
        [0, 5], [-5, 0], extend_x=0, to_edge=mn.LEFT
    )

    class IBTest(BlueprintImg):
        def construct(self):
            # setup an instruction board        
            ib = InstructionBoard(axis)        
            #self.add(ib.complex_plane)
            # self.add(ib.grid)
            # imitate BlueprintImg style
            self.camera.background_color = STYLE.scene.background_color  # ty: ignore[invalid-assignment]

            # show the title            
            title = ib.typeset_title(r"m := \procname{misenk}(A, B)")
            self.play(mn.Create(title))
            # show the pre-condition
            condition, mark = ib.typeset_precondition(r"\gegeben A, B")
            self.play(mn.Create(mark))
            self.play(mn.Create(condition))
            #
            instruction = r"r \in \realSet; r > \nicefrac{\segment{AB}}{2}"
            (instr_tex, mark) = ib.typeset_instruction(instruction)
            self.play(mn.Create(mark))
            self.play(mn.FadeIn(instr_tex))
            # comment
            comment = r"(to ensure that $k_1$ $k_2$ intersect at two distinct points.)"
            mn_cmt = ib.typeset_comment(comment)
            self.play(mn.FadeIn(mn_cmt))

            # further instructions
            instructions = [
                r"k_1 := \procname{kr}(A, r)",
                r"k_2 := \procname{kr}(B, r)",
                r"\{C, D\} := k_1 \cap k_2",
                r"m := CD"
            ]
            for instruction in instructions:
                (instr_tex, mark) = ib.typeset_instruction(instruction)
                self.play(mn.Create(mark))
                self.play(mn.FadeIn(instr_tex))
            
            # QED
            (qed, mark) = ib.quod_erat_demonstrandum()
            self.play(mn.Create(mark))
            self.play(mn.Create(qed))
            
    img = render_manim_scene(lambda: IBTest(), "IB_Misenk")
    assert img.is_file()


def test_ib_paff():
    axis = Blueprint.make_axis(
        [0, 5], [-5, 0], extend_x=0, to_edge=mn.LEFT
    )

    class IBTest_paff(mn.Scene):
        def construct(self):
            # setup an instruction board        
            ib = InstructionBoard(axis)        
            #self.add(ib.complex_plane)
            self.add(ib.grid)
            # imitate BlueprintImg style
            self.camera.background_color = STYLE.scene.background_color  # ty: ignore[invalid-assignment]        

            # show the title
            title = ib.typeset_title(r"X_2 := \procname{paff}(X_1; s, A_1, A_2)")
            self.play(mn.Create(title))

            # pre-condition
            condition = ib.typeset_precondition(r"\gegeben \alpha \text{~durch~} s, A_1, A_2; X_1")
            self.play(mn.Create(condition[1]))
            self.play(mn.Create(condition[0]))

            # qed
            (qed, mark) = ib.quod_erat_demonstrandum()
            self.play(mn.Create(mark))
            self.play(mn.Create(qed))

    img = render_manim_image(lambda: IBTest_paff(), "IB_Paff")
    assert img.is_file()

