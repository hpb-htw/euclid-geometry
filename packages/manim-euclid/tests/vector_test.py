import manim as mn
from manim_euclid import Blueprint, render_manim_image


def test_draw_vector():
    a = 1 + 3j; b = -1 + 4j
    def draw():
         grid = Blueprint.make_axis([-1,1], [3, 4])
         bp = Blueprint(grid)
         bp.draw_vector(a, b, stroke_color=mn.RED_E)
         return bp.get_scene()
    img = render_manim_image(draw, "BlueprintDrawVector")
    img.exists()