from manim_euclid import (
    Blueprint, 
    STYLE,
    render_manim_image, render_manim_scene, merge,
    BlueprintImg, 
    Procedure, InstructionBlock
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
            ci = InstructionBlock(instructions, self)                        
            _,c_plane = ci.typeset(position, 5, length_scale=0.65)
            
            
            # <debug>
            style = merge(STYLE.dot, {'fill_color': STYLE.scene.emphasis_color})
            self.add(mn.Dot(position, **style.to_dict()  ))
            origin = c_plane.n2p(0)
            self.add(mn.Dot(origin, **STYLE.dot.to_dict() ))
            c_plane.add_coordinates()
            self.add(c_plane) 
            ext_coordinate = ci.get_bottom_ext_point()
            ext_dot = mn.Dot( ext_coordinate, **STYLE.dot.to_dict() )
            self.add(ext_dot)
            anchor_coordinate = ci.get_bottom_anchor()
            b_anchor_dot = mn.Dot(anchor_coordinate, **style.to_dict() )
            self.add(b_anchor_dot)
            # </debug>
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
                self,
                position,
                5, 
                length_scale=0.65
            )
            title, param, line = proc.typeset_head()
            self.play(mn.Succession(
                mn.FadeIn(title), mn.FadeIn(param),
                mn.Create(line)
            ))
            proc.debug_bottom_anchor_point(self)

            define_radius = InstructionBlock([
                r"r \in \realSet; r > \nicefrac{\segment{AB}}{2}",
                r"#(to ensure that $k_1$ and $k_2$",
                r"#intersect at two distinct points.)"
            ], self)
            cmd_list, line = proc.typeset_instruction(define_radius)
            self.play(mn.Succession(                
                InstructionBlock.animate_instruction(
                    cmd_list, 
                    mn.FadeIn, 
                    mn.Create),
                mn.Create(line),
            ))
            proc.debug_bottom_anchor_point(self)

            draw_k1 = InstructionBlock([
                r"k_1 := \procname{kr}(A, r)"
            ], self)
            proc.typeset_instruction(draw_k1)
            proc.debug_bottom_anchor_point(self)
            
            draw_k2 = InstructionBlock([
                r"k_2 := \procname{kr}(B, r)"             
            ], self)
            proc.typeset_instruction(draw_k2)
            proc.debug_bottom_anchor_point(self)

            intersection_points = InstructionBlock([
                r"\{C, D\} := k_1 \cap k_2"
            ], self)
            proc.typeset_instruction(intersection_points)
            proc.debug_bottom_anchor_point(self)

            draw_mediator = InstructionBlock([
                r"m := CD"
            ], self)
            proc.typeset_instruction(draw_mediator)
            proc.debug_bottom_anchor_point(self)
            
            proc.typeset_qed()
            proc.debug_bottom_anchor_point(self)

            self.wait()
    
    img = render_manim_scene(lambda: IBTest(), "IB_MisenkProcedure")
    assert img.is_file()








