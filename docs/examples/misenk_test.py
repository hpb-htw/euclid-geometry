from misenk import ProcMisenk

def test():    
    from manim_euclid import render_manim_scene
    video = render_manim_scene(lambda : ProcMisenk(), "Misenk")
    assert video.exists()