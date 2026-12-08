from manim_euclid import (
    Blueprint, InstructionBoard,  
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
            pass
            
    img = render_manim_scene(lambda: IBTest(), "IB_Misenk")
    assert img.is_file()


def test_ib_paff():
    axis = Blueprint.make_axis(
        [0, 5], [-5, 0], extend_x=0, to_edge=mn.LEFT
    )

    class IBTest_paff(mn.Scene):
        def construct(self):
            pass

    img = render_manim_image(lambda: IBTest_paff(), "IB_Paff")
    assert img.is_file()

