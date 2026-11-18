import manim as mn
from manim_euclid import BlueprintImage, render_manim_image

class DrawAVector:
    def __init__(self):
        self.a = a = 1 + 3j; self.b = -1 + 4j
        self.bp = None

    def initial(self):
        grid = BlueprintImage.make_axis([-1, 1], [3, 4])
        self.bp = BlueprintImage(grid)

    def draw(self):
        self.bp.draw_points(self.a, self.b, stroke_color=mn.RED_E)

    def make_picture(self):
        self.initial()
        self.draw()
        return self.bp.get_scene()

def test_draw_vector_2():
    d = DrawAVector()
    render_manim_image(lambda : d.make_picture(), "VectorTest_DrawVector2")


def test_draw_vector():
    a = 1 + 3j; b = -1 + 4j
    bp = None
    def initial():
        global bp
        grid = BlueprintImage.make_axis([-1, 1], [3, 4])
        bp = BlueprintImage(grid)
        return bp.get_scene()

    def draw():
        global bp
        bp.draw_vector(a, b, stroke_color=mn.RED_E)
        return bp.get_scene()

    def make_picture():
        initial()
        return draw()

    img = render_manim_image(make_picture, "VectorTest_DrawVector")
    img.exists()