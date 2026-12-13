from typing import Callable, Any, Sequence
type Item = (
    str
    | Callable[[], Any]
    | None
    | tuple[str, Sequence["Item"]]
)

from manim_euclid import (
    Blueprint, 
    STYLE,
    render_manim_image, render_manim_scene, merge,
    BlueprintImg, 
    Procedure, Decoratable, InstructionBlock, DecoratorInstruction
)




import manim as mn

def test_misenk_block():    
    class IBTest(BlueprintImg):
        def construct(self):
            self.camera.background_color = STYLE.scene.background_color  # ty: ignore[invalid-assignment]
            instructions = [
                r"r \in \realSet; r > \nicefrac{\segment{AB}}{2}",
                r"#(to ensure that $k_1$ $k_2$ intersect ",
                r"#at two distinct points.)",
                r"k_1 := \procname{kr}(A, r)",
                r"k_2 := \procname{kr}(B, r)",
                r"\{C, D\} := k_1 \cap k_2",
                r"m := CD",
                r"\qed"
            ]
            position = 5*mn.LEFT + 2*mn.UP
            ext_point = position + (0 + 0.85*mn.UP)
            ci = InstructionBlock(instructions)                        
            cmd_list = ci.typeset(position, ext_point, 5, length_scale=0.65)
            self.play(
                InstructionBlock.animate_instructions(cmd_list)
            )
            self.wait()
            pass
    
    img = render_manim_scene(lambda: IBTest(), "IB_MisenkBlock")
    assert img.is_file()


def test_misenk_procedure():
    class IBTest(BlueprintImg):
        def construct(self):
            self.camera.background_color = STYLE.scene.background_color  # ty: ignore[invalid-assignment]
            position = 7*mn.LEFT + 3*mn.UP
            proc = Procedure(
                r"m := \procname{misenk}(A, B)",
                r"\gegeben A, B",
                position,
                5, 
                length_scale=0.65
            )
            title, param = proc.typeset_head()
            self.play(mn.FadeIn(title))
            self.play( mn.FadeIn(param))

            instruction_blocks = [
                [
                    r"r \in \realSet; r > \nicefrac{\segment{AB}}{2}",
                    r"#(to ensure that $k_1$ and $k_2$",
                    r"#intersect at two distinct points.)"
                ],
                [
                    r"k_1 := \procname{kr}(A, r)"
                ],
                [
                    r"k_2 := \procname{kr}(B, r)"
                ],
                [
                    r"\{C, D\} := k_1 \cap k_2"
                ],
                [
                    r"m := CD"
                ]
            ]
            for cmds in instruction_blocks:
                ib = InstructionBlock(cmds)
                ins = proc.typeset_instruction(ib)
                self.play(
                    InstructionBlock.animate_instructions(ins),
                )

            qed,mark = proc.typeset_qed()
            self.play(mn.Create(mark,rate_func=mn.linear))
            self.play(mn.FadeIn(qed))

            self.wait()
    
    img = render_manim_scene(lambda: IBTest(), "IB_MisenkProcedure")
    assert img.is_file()


def test_paff_procedure():
    class IBTest(BlueprintImg):
        def construct(self):
            self.camera.background_color = STYLE.scene.background_color  # ty: ignore[invalid-assignment]
            position = 7*mn.LEFT + 3*mn.UP
            proc = Procedure(
                r"X_2 := \procname{paff}(X_1; s, A_1, B_1)",
                r"\gegeben \alpha \text{~durch~} s, A_1, A_2; X_1",
                position,
                5, 
                length_scale=0.45
            )
            title, param = proc.typeset_head()
            self.play(mn.FadeIn(title))
            self.play( mn.FadeIn(param))

            callback_1 = lambda : print("nothing")
            callback_2 = lambda : print("nothing")
            callback_3 = lambda : print("nothing")
            callback_4 = lambda : print("nothing")
            callback_5 = lambda : print("nothing")
            callback_6 = lambda : print("nothing")
            instructions = [
                (r"\falls{X_1 \in s}", [
                    r"g_1 := A_1X_1", 
                    callback_1,
                    (r"\falls{g_1 || s}", [
                        r"g_2 := A_2 || s",
                        callback_2
                    ]),
                    (r"\sonst", [
                        r"g_2 := A_2", 
                        callback_3
                    ]),
                    r"X_2 := (X_1||A_1A_2) \cup g_2", 
                    callback_4
                ]),
                (r"\sonst", [
                    "# $(X_1 \in A_1A_2)$",
                    r"B_1 \text{beliebig mit} B_1 \not \in A_1 A_2, B_1 \not \in s", 
                    callback_5,
                    r"B_2 := \procname{paff} (B_1; s, A_1, A_2)",
                    r"X_2 := \procname{paff} (X_1; s, B_1, B_2)", 
                    callback_6
                ])
            ]
            self.play_instructions(proc, instructions)
            qed,mark = proc.typeset_qed()
            self.play(mn.Create(mark,rate_func=mn.linear))
            self.play(mn.FadeIn(qed))

            self.wait()


        def play_instructions(self, parent: Procedure | DecoratorInstruction,
                          instructions: Sequence[Item]) -> None:
            """typesets and animates the instructions below parent"""
            for item in instructions:
                match item:
                    case str(text):
                        self._play_below(parent, InstructionBlock([text]))
                    case (str(text), list(body)):
                        decorator = DecoratorInstruction(text)
                        self._play_below(parent, decorator)
                        self.play_instructions(decorator, body)
                    case _ if callable(item):
                        item()
                    case _:
                        raise TypeError(f"Invalid instruction: {item!r}")

        def _play_below(self, parent: Procedure | DecoratorInstruction,
                        instruction: Decoratable) -> None:
            cmd_list = parent.typeset_instruction(instruction)
            self.play(InstructionBlock.animate_instructions(cmd_list))


        
    img = render_manim_scene(lambda: IBTest(), "IB_PaffProcedure")
    assert img.is_file()





