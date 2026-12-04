import pytest
from dataclasses import fields

from manim_euclid.color_brewer import ColorData
import manim as mn

from manim_euclid import (
    Blueprint, BlueprintImg, LabelPosition as LP, use_color_scheme, 
    render_manim_scene,    
    ColorBrewer as cb
)

from style_demo import StyleObject


class ProxyStyleDemo(StyleObject):

    def set_color_name(self, color_name):
        self._color_name = color_name
        return self

    def construct(self):
        super().construct()
        label = mn.Label(
            mn.MathTex( f"\\texttt{{{self._color_name}}}" ),
            label_config={
                "color": mn.WHITE,
                "font_size": 48,
            },
            box_config={
                "color": mn.BLACK,
                "fill_opacity": 1,
                "buff": 0.125,
            },
        ).to_edge(mn.UP)
        self.add(label)

@pytest.fixture
def wrap_color():    
    yield 123

    use_color_scheme(cb().ANNA)

def test_generate_all_schemata(wrap_color):
    color_schemata = cb()
    for f in fields( color_schemata ):
        name = f.name
        schema = color_schemata.__getattribute__(name)
        if isinstance(schema, ColorData):
            use_color_scheme(schema)
            result = render_manim_scene(lambda: ProxyStyleDemo().set_color_name(name), f"ColorSchema_{name}")

