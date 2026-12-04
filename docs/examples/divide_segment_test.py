from divide_segment import DivideSegment

def test():    
    from manim_euclid import render_manim_scene
    video = render_manim_scene(lambda : DivideSegment(), "DivideSegment")
    assert video.exists()