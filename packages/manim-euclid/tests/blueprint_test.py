import pytest
import manim as mn
from manim_euclid import Blueprint, Style, styling, render_manim_image, STYLE, BlueprintImg, render_manim_scene


def test_general_usage():
    # --8<-- [start:BlueprintTestGeneralUsage]
    from manim_euclid import (
        Blueprint, Style, styling, STYLE,
        render_manim_image, render_manim_scene
    )
    import manim as mn
    style = Style()
    # Do some customizing:
    style.scene.background_color = "#ffc7f2" # Pink+violet
    class Draw(mn.Scene):
        def __init__(self):
            super().__init__()
            self.axis = Blueprint.make_axis([-1, 1], [0, 4])
            self.bp = Blueprint(self.axis)

        def initial_grid(self):
            self.play(mn.Create(self.bp.grid), run_time=3)
            self.play(mn.Create(self.bp.ticks), run_time=1)

        def draw(self):
            a = self.bp.map_point(1 + 3j)
            b = self.bp.map_point(-1 + 4j)
            self.play( mn.Create(a), mn.Create(b) )

        def construct(self) -> None:            
            self.initial_grid()
            self.draw()
            self.wait()

    with styling(style): # now STYLE is set to style in this context
        mn.config.background_color = STYLE.scene.background_color
        img = render_manim_scene(lambda : Draw(), "BlueprintTestGeneralUsage")        
        assert img.is_file()
        img = render_manim_image(lambda : Draw(), "BlueprintTestGeneralUsage")
        assert img.is_file()
    pass
    # --8<-- [end:BlueprintTestGeneralUsage]

def test__cal_extend():
    pa = 3+0j; pb=5+4j
    axis = Blueprint.make_axis([0, 5], [0,4])
    bp = Blueprint(axis)
    (a_x, b_x) = bp._cal_extend(pa, pb, k=(0.5, 0.1), k_is_relative=False)
    assert abs(a_x) == pytest.approx(0.5)
    assert abs(b_x) == pytest.approx(0.1)
    
