from manim_euclid import (
    Blueprint, InstructionBoard,  
    STYLE,
    render_manim_image, render_manim_scene, BlueprintImg, ComposedInstruction, merge
)

import manim as mn

def test_misenk_block():
    axis = Blueprint.make_axis(
        [0, 5], [-5, 0], extend_x=0, to_edge=mn.LEFT
    )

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
            ci = ComposedInstruction(instructions)            
            bi,c_plane = ci.typeset(position, 5, length_scale=0.65)
            for (cmd, mark) in bi:
                if mark is not None:
                    self.play( mn.Create(mark) )
                self.play( mn.FadeIn(cmd) )

            # <debug>
            style = merge(STYLE.dot, {'fill_color': STYLE.scene.emphasis_color})
            self.add(mn.Dot(position, **style.to_dict()  ))
            origin = c_plane.n2p(0)
            self.add(mn.Dot(origin, **STYLE.dot.to_dict() ))
            #c_plane.add_coordinates()
            self.add(c_plane) 
            # </debug>
            self.wait()
            pass
    
    img = render_manim_scene(lambda: IBTest(), "IB_MisenkBlock")
    assert img.is_file()