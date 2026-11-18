# this class is a drop-in replacement for the deprecated BlueprintImage
from .style import STYLE
from .blueprint import Blueprint

from manim import *

class BlueprintImg(Scene):

    def __init__(self, axis:tuple[ComplexPlane, VGroup], add_coordinates=False, add_grid=True):
        super().__init__()
        self.bp = Blueprint(axis)
        self.camera.background_color = STYLE.scene.background_color
        if add_grid:
            self.add(self.bp.grid)
        if add_coordinates:
            self.add(self.bp.complex_plane)
            self.add(self.bp.ticks)

    def draw_point(self, p:complex, **kwargs) -> Dot:
        dot = self.bp.draw_point(p, **kwargs)
        self.play( Create(dot) )
        return Dot


    def get_scene(self):
        return self.scene

    pass



