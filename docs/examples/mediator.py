# --8<-- [start:Mediator]
from turtle import st
import manim as mn
from euclid_geometry.intersection import intersection_cc, intersection_ll
from manim_euclid import Blueprint, BlueprintImg, LabelPosition as LP, STYLE, merge

from euclid_geometry import (
    Point, Line, 
    Circle, circle
)


a = Point(1, 2)
b = Point(5.5, 4)

lAB = Line(a,b)
# Open the compass to a radius greater than half the length of the segment AB
radius = lAB.length / 2 + 1

c1 = Circle(*circle.through(a, r=radius))
c2 = Circle(*circle.through(b, r=radius))
p1,p2 = intersection_cc(c1, c2)

m = intersection_ll(lAB, Line(p1, p2))
if m is None:
    raise ValueError(f"Intersection not found, r = {radius}")


axis = Blueprint.make_axis(
    [0, 6], [2, 4], 
    length_scale=1,
    to_edge=mn.RIGHT
)
    

class FindMediator(BlueprintImg):
    def construct(self):
        self.setup_axis(axis, add_coordinates=False, add_grid=False)
        self.last_instruction = None
        
        self.describe_task()

        self.last_instruction = self.setup_compass()
        self.wait(1.5)

        self.last_instruction = self.draw_A_circle()
        self.wait(2)
                
        self.last_instruction = self.draw_B_circle()
        self.wait(1)
        
        self.connect_intersection_points()
    
    def describe_task(self):
        title = mn.Tex(r"""
        Let \(A\) and \(B\) be two distinct points in the Euclidean plane, \\
        defining the line segment \(\overline{AB}\).        
        """, **STYLE.label.to_dict())
        title.to_edge(mn.UP)
        self.add(title)
        # setup of task
        self.draw_labeled_points([
            (a, "A", LP(d=90)), (b, "B", LP(d=90))
        ])
        self.draw_line( lAB )        
        self.wait(1)

    def setup_compass(self):
        return self.write_instruction([
            r"Open the compass to a radius greater than half the length of segment $\overline{AB}$.",
            r"Maintain this compass opening throughout the construction to ensure ",
            r"that the arcs intersect at two distinct points."
        ])

    def draw_A_circle(self):
        if self.last_instruction is not None:
            self.play( mn.FadeOut( self.last_instruction) )
        instruction = self.write_instruction([
            r"Place the compass point at \(A\).",
            r"Without changing the compass opening, draw two arcs on opposite sides ",
            r"of the line containing segment \(\overline{AB}\)."
        ])
        # draw a compass trace from a to {b, p1, p2}
        self.draw_compass( (a, p1), d = (5, 5), animation_time=0.25 )
        self.draw_compass( (a, p2), d=  (5, 5), animation_time=0.25 )
        return instruction

    def draw_B_circle(self):
        if self.last_instruction is not None:
            self.play(mn.FadeOut( self.last_instruction) )
        instruction = self.write_instruction([
            r"Keeping the same compass opening, place the compass point at \(B\).",
            r"Draw two arcs on the same respective sides of the line containing segment \(\overline{AB}\),",
            r"such that they intersect the corresponding arcs drawn from \(A\)."
        ])
        self.draw_compass( (b, p1), d = (5, 5), animation_time=0.5 )
        self.draw_labeled_point( (p1, "P_1", LP(d=30)), animation=mn.FadeIn)
        self.draw_compass( (b, p2), d = (5, 5), animation_time=0.5 )
        self.draw_labeled_point( (p2, "P_2", LP(d=30)), animation=mn.FadeIn)
        return instruction

    def connect_intersection_points(self):
        if self.last_instruction is not None:
            self.play( mn.FadeOut( self.last_instruction) )
        instruction = self.write_instruction([
            r"Draw the straight line passing through points \(P_1\) and \(P_2\).",
            r"The resulting line is the mediator of segment \(\overline{AB}\)."
        ])        
        self.draw_line( (p1,p2), animation=mn.Create )
        
        self.draw_point(m, animation=mn.FadeIn)  # ty: ignore[invalid-argument-type]
        return instruction
        

    def write_instruction(self, text):
        style = merge(STYLE.label, {}).to_dict()        
        instructions = [
            mn.Tex(t,  **style) for t in text
        ]
        content = mn.VGroup(*instructions)
        content.arrange(mn.DOWN, aligned_edge=mn.LEFT)
        content.to_edge(mn.LEFT)
        self.add(content)
        return content
# --8<-- [end:Mediator]

