from enum import Enum

from . import EPSILON
from .point import Point, PointPosition
from .line import Line

class Circle:
    def __init__(self, center:Point, through:Point):
        r"""

        ```pycon
        >>> from euclid_geometry import Point
        >>> center = Point(1, 3)
        >>> through = Point(1, 2)
        >>> circle = Circle(center, through)
        >>>
        ```

        Parameters
        ----------
        center
        through
        """
        pass

    @classmethod
    def through(cls, c:Point, r:float)-> "Circle":
        r"""
        Static method to create a circle with c as center an r as radius

        ```pycon
        >>> from euclid_geometry import Point, Circle
        >>> center = Point(0,0); radius = 5
        >>> circle = Circle.through(center, radius)
        ```

        Parameters
        ----------
        c
        r

        Returns
        -------

        """
        pt = c + Point(r, 0)
        return cls(c, pt)

    @classmethod
    def diameter(cls, pa:Point, pb:Point, swap:bool=False)-> "Circle":
        return None

    def is_tangent(self, l:Line)-> bool:
        r"""
        This method checks whether a given line is tangent to the circle. It returns a boolean value:

            * true if the line is tangent,
            * and false otherwise.

        ```pycon
        >>> from euclid_geometry import Point, Circle
        >>> pA = Point(0, 0); pB = Point(0,2)
        >>> cAB = Circle(pA, pB)
        >>> pC = Point(2, 2); pD = Point(2, 3)
        >>> lCD = Line(pC, pD)
        >>> cAB.is_tangent(lCD)
        True
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([],[])
        ...     bp = BlueprintImage(axis)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "")
        >>> img.exists()
        TRUE
        >>>
        ```

        Parameters
        ----------
        l

        Returns
        -------

        """
        return False

    def is_secant(self, l:Line):
        r"""
        S. `is_tangent`

        ```pycon
        >>> from euclid_geometry import Point, Circle
        >>> pA = Point(, ); pB = Point(, )
        >>> lAB = Line(pA, pB)
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([],[])
        ...     bp = BlueprintImage(axis)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "")
        >>> img.exists()
        TRUE
        >>>
        ```

        Parameters
        ----------
        l

        Returns
        -------

        """
        return False

    def is_disjoint(self, l:Line)-> bool:
        r"""
        S. `is_tangent`

        Parameters
        ----------
        l

        Returns
        -------

        """
        return False

    def power(self, pt:Point)-> float:
        r"""
        [tkz-elements:13.3.4] The power method computes the power of a point with respect to the given circle. It is defined as:

        \[
            power(P) = OP^2 - r^2
        \]

        ```pycon
        >>> from euclid_geometry import Point, Circle
        >>> pA = Point(, ); pB = Point(, )
        >>> lAB = Line(pA, pB)
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([],[])
        ...     bp = BlueprintImage(axis)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "")
        >>> img.exists()
        TRUE
        >>>
        ```

        Parameters
        ----------
        pt

        Returns
        -------

        """
        return None

    def position(self, pt:Point)-> PointPosition:
        r"""

        Parameters
        ----------
        pt

        Returns
        -------

        """
        return None

    def relation(self, c2:"Circle", epsilon:float=EPSILON)-> "CircleRelation":
        return None

    # method circles_position wird nicht implementiert (nutze relation)

    #---------------------
    # methods return a Point
    # ---------------------
    def get(self):
        r"""

        ```pycon
        >>> from euclid_geometry import Point, Circle
        >>> pA = Point(, ); pB = Point(, )
        >>> lAB = Line(pA, pB)
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([],[])
        ...     bp = BlueprintImage(axis)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "")
        >>> img.exists()
        TRUE
        >>>
        ```

        Returns
        -------

        """
        return (self.center, self.through)

    def antipode(self, pt:Point):
        r"""

        ```pycon
        >>> from euclid_geometry import Point, Circle
        >>> pA = Point(, ); pB = Point(, )
        >>> lAB = Line(pA, pB)
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([],[])
        ...     bp = BlueprintImage(axis)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "")
        >>> img.exists()
        TRUE
        >>>
        ```

        Parameters
        ----------
        pt

        Returns
        -------

        """
        return

    def midarc(self, pA:Point, pB:Point)-> Point:
        r"""
        ```pycon
        >>> from euclid_geometry import Point, Circle
        >>> pA = Point(, ); pB = Point(, )
        >>> lAB = Line(pA, pB)
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([],[])
        ...     bp = BlueprintImage(axis)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "")
        >>> img.exists()
        TRUE
        >>>
        ```
        Parameters
        ----------
        pA
        pB

        Returns
        -------

        """
        return

    def point(self, ration:float, pt:Point=None)-> Point:
        r"""

        ```pycon
        >>> from euclid_geometry import Point, Circle
        >>> pA = Point(, ); pB = Point(, )
        >>> lAB = Line(pA, pB)
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([],[])
        ...     bp = BlueprintImage(axis)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "")
        >>> img.exists()
        TRUE
        >>>
        ```

        Parameters
        ----------
        ration
        pt

        Returns
        -------

        """
        return

    def random(self, inside:bool=False)-> Point:
        r"""
        ```pycon
        >>> from euclid_geometry import Point, Circle
        >>> pA = Point(, ); pB = Point(, )
        >>> lAB = Line(pA, pB)
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([],[])
        ...     bp = BlueprintImage(axis)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "")
        >>> img.exists()
        TRUE
        >>>
        ```
        Parameters
        ----------
        inside

        Returns
        -------

        """
        return

    def internal_similitude(self, c:"Circle")-> Point:
        r"""

        ```pycon
        >>> from euclid_geometry import Point, Circle
        >>> pA = Point(, ); pB = Point(, )
        >>> lAB = Line(pA, pB)
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([],[])
        ...     bp = BlueprintImage(axis)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "")
        >>> img.exists()
        TRUE
        >>>
        ```

        Parameters
        ----------
        c

        Returns
        -------

        """
        return

    def external_similitude(self, c:"Circle")-> Point:
        r"""

        ```pycon
        >>> from euclid_geometry import Point, Circle
        >>> pA = Point(, ); pB = Point(, )
        >>> lAB = Line(pA, pB)
        >>> from manim_euclid import BlueprintImage, render_manim_image
        >>> def draw():
        ...     axis = BlueprintImage.make_axis([],[])
        ...     bp = BlueprintImage(axis)
        ...     return bp.get_scene()
        >>> img = render_manim_image(draw, "")
        >>> img.exists()
        TRUE
        >>>
        ```

        Parameters
        ----------
        c

        Returns
        -------

        """
        return


    pass


class CircleRelation(Enum):
    DISJOINT_EXT = "DISJOINT_EXT"
    TANGENT_EXT = "TANGENT_EXT"
    SECANT = "SECANT"
    TANGENT_INT = "TANGENT_INT"
    DISJOINT_INT = "DISJOINT_INT"
    CONCENTRIC = "CONCENTRIC"
    COINCIDENT ="COINCIDENT"
