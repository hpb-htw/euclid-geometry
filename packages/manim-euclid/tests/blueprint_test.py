import manim as mn
from manim_euclid import Blueprint, Style, styling, render_manim_image, STYLE, BlueprintImg, render_manim_scene


class DrawPoints(mn.Scene):

    def __init__(self):
        super().__init__()
        self.axis = Blueprint.make_axis([-1, 1], [0, 4])
        self.bp = Blueprint(self.axis)

    def setup_background(self):
        self.camera.background_color = STYLE.scene.background_color

    def initial_grid(self):
        self.play(mn.Create(self.bp.grid), run_time=3)
        self.play(mn.Create(self.bp.ticks), run_time=1)

    def draw(self):
        a = self.bp.draw_point( 1 + 3j)
        b = self.bp.draw_point(-1 + 4j)
        self.play( mn.Create(a), mn.Create(b) )

    def construct(self) -> None:
        self.setup_background()
        self.initial_grid()
        self.draw()
        self.wait()


def test_general_usage():
    style = Style()
    with styling(style):
        img = render_manim_image(lambda : DrawPoints(), "BlueprintTestDrawPoints")
        assert img.exists()
    pass


