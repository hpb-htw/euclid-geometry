from manim import UL, DR, UP, LEFT
from manim_euclid.procedure_scene import Begin, Column, Item, ProcedureScene, Row, Vanish

from manim_euclid import (
    Blueprint, 
    STYLE,
    render_manim_image, render_manim_scene, merge,
    BlueprintImg, 
    Procedure, Decoratable, InstructionBlock, DecoratorInstruction
)

def test_pkol():
    instructions = [
        (r"\falls{X_1 \in s}", [
            r"X_2 := Y_1"
        ]),
        (r"\falls{X_1 \not\in A_1A_2}", [
            r"g_1 := A_1X",
            (r"\falls{g_1 || s}", [
                r"g_2 := A_2 || s"
            ]),
            (r"\sonst", [
                r"g_2 := A_2(g_1\cap s)"
            ]),
            r"X_2 := ZX_1 \cap g_2"
        ]),
        (r"\sonst", [
            r"B_1 \in s \beliebig \text{~mit~} B_1 \not\in A_1A_2",
            r"B_2 := \procname{pkol}(B_1; s, Z, A_1, A_2)",
            r"X_2 := \procname{pkol}(X_1; s, Z, B_1, B_2)"
        ]),
        r"\qed"
    ]
    class Demo(ProcedureScene, BlueprintImg):
        def construct(self):
            self.camera.background_color = STYLE.scene.background_color  # ty: ignore[invalid-assignment]
            self.play_procedure(
                r"X_2 := \procname{pkol}(X_1; s, Z,A_1,A_2)", 
                r"\gegeben \kappa \text{~durch~} s, Z, A_1, A_2 \text{~\mit~} Z\in A_1A_2; A_1",
                instructions, 
                position=3.5*UP + 7*LEFT,
                scale=0.45
            )
    img = render_manim_scene(lambda: Demo(), "ProcedureScene_pkol")
    assert img.is_file()




def test_kolger():
    class Demo(ProcedureScene, BlueprintImg):
        def construct(self):
            self.camera.background_color = STYLE.scene.background_color  # ty: ignore[invalid-assignment]
            instructions: list[Item] = [
                r"S\in s \text{~beliebig~} (S \neq A_1 A_2 \cap s) \text{~mit~} Z \in A_1 A_2",
                # r"# mit $Z \in A_1 A_2$",
                r"# parallel:",
                Row([
                    Column([
                        r"V_1 := A_1S \cap (Z||A_2S)",
                        r"v = V_1 || s"
                    ], width=8),
                    [
                        r"F_2 := A_2S \cap (Z||A_1S)",
                        r"f = F_2 || s"
                    ]
                ]),
                r"\qed",
            ]
            self.play_procedure(r"(v, f) := \procname{kolger}(\kappa)", 
                                r"\gegeben \kappa \text{~durch~} s, Z, A_1, A_2",
                                instructions, position=3*UP + 7*LEFT,
                                scale=0.6)
    img = render_manim_scene(lambda: Demo(), "ProcedureScene_kolger")
    assert img.is_file()


