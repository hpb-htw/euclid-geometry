import math

from manim_euclid.color_brewer import ColorData
from dataclasses import fields
from euclid_geometry.intersection import intersection_ll
import manim as mn
from euclid_geometry import Point, Line, Circle, Vector, TAU
from manim_euclid import (
    Blueprint, BlueprintImg, LabelPosition as LP, use_color_scheme, 
    render_manim_scene,
    ColorBrewer as cb
)


points = [ Point(i,8) for i in range(1,5) ]
line = Line( Point(0, 7.5), Point(5, 7.5) )
v = Vector(Point(0, 6.5), Point(5, 6.5))
c = Circle(Point(2.5,3.5), Point(5, 3.5))
compass = ( 9 + 5j, 9 + 8j )

parts = 5; center = 8.8+4j; r = 2
unit = TAU/parts; phi = lambda i : i * unit + math.pi/4
vertex = lambda i : r*math.cos( phi(i) ) + r*math.sin( phi(i) )*1j
vertices = [ Point(center + vertex(i) ) for i in range(parts) ]

axis = Blueprint.make_axis([0, 20], [0, 8], length_scale=0.65)
class StyleObject(BlueprintImg):
    def construct(self):
        self.setup_axis(axis)
        self.draw_points(points)
        self.draw_segment(line)
        self.draw_vector(v.get())
        self.draw_circle(c)
        self.draw_compass( compass, d=45)
        self.draw_polygon(vertices)

color_schemata = cb()
for f in fields( color_schemata ):
    name = f.name
    schema = color_schemata.__getattribute__(name)
    if isinstance(schema, ColorData):
        use_color_scheme(schema)
        result = render_manim_scene(lambda: StyleObject(), f"ColorSchema_{name}")


