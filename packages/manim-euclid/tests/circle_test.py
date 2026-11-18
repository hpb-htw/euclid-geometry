from manim import *
from manim_euclid import Blueprint, render_manim_image

def construct() -> Scene:
     grid = Blueprint.make_axis([0,5], [0,5])
     bp = Blueprint(grid, add_grid=True)
     center = 2.5+2.5j
     bp.draw_circle( center, 0+0j )
     bp.draw_point(center)
     return bp.get_scene()

img = render_manim_image(construct, "BlueprintDrawCircle")
img.is_file()