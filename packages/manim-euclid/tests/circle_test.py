from manim import *
from manim_euclid import BlueprintImage, render_manim_image


def test_draw_circle():
    def construct() -> Scene:
         grid = BlueprintImage.make_axis([0, 5], [0, 5], length_scale=1.05)
         bp = BlueprintImage(grid, add_grid=True)
         center = 2.5+2.5j; through = 0+0j
         bp.draw_circle( center, through )
         bp.draw_points(center, through)
         return bp.get_scene()

    img = render_manim_image(construct, "CircleTest_DrawCircle")
    img.is_file()

