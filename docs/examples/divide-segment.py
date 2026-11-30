from euclid_geometry.intersection import intersection_ll
import manim as mn
from euclid_geometry import Point, Line
from manim_euclid import Blueprint, BlueprintImg, LabelPosition as LP, render_manim_scene


parts = 5
a = Point(0, 3)
b = Point(7, 5)
lAB = Line(a, b)

c = Point(8, 2)
lAC = Line(a, c)
unit_length = 1.5

pp = [a]

for i in range(1, parts+1):
    last_point = pp[i-1]
    pp.append( lAC.point_at_distance(unit_length, last_point) )
base_line = Line(pp[-1], b)

divisor_points = []
divisor_lines = []
for p in pp[-2::-1]:
    ll = base_line.parallel_from(p)
    pi = intersection_ll(ll, lAB)
    divisor_points.append( pi )
    divisor_lines.append( Line(p, pi) )
    
axis = Blueprint.make_axis([0, 8], [0,5])

class DivideSegment(BlueprintImg):
    def construct(self) -> None:
        self.setup_axis(axis, add_coordinates=False,add_grid=False)
        self.draw_labeled_points([
            (a, "A", LP(dir=90)), (b, "B", LP(dir=70))
        ])
        self.draw_line(lAB)
        self.draw_line(lAC, k=(0,0.2), animation=mn.Create)
        for i in range(1, parts+1):
            self.draw_compass((pp[i-1], pp[i]), d=5, animation_time=1)
            self.draw_point(pp[i])
        self.draw_line(base_line,animation=mn.Create)
        for idx in range(parts):
            self.draw_line(divisor_lines[idx], animation=mn.Create)
            self.draw_point(divisor_points[idx], animation=mn.FadeIn)
        #self.wait()
        

#video = render_manim_scene(lambda : DrawPoints(), "BlueprintImgDrawPoints")
#assert video.exists()