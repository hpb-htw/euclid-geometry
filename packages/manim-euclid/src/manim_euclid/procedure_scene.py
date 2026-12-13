"""Animated pseudocode procedures with Manim.

Grid units: columns count to the right, lines count downwards.
"""
from collections.abc import Callable, Generator, Sequence
from dataclasses import dataclass
from typing import Any

from manim import (
    DOWN, LEFT, RIGHT,
    Create, FadeIn, FadeOut, MathTex, Scene, Succession, Tex, TexTemplate,
    VGroup, VMobject, linear,
)
from numpy.typing import NDArray

from .style import STYLE

ib_template = TexTemplate()
ib_template.add_to_preamble(r"""
\usepackage{amsthm}
\usepackage{nicefrac}
\newcommand{\procname}[1]{\mathsf{#1}}
\newcommand{\segment}[1]{\overline{#1}}
\newcommand{\gegeben}{\text{geg.:~}}
\newcommand{\falls}[1]{\text{falls~}{#1}:}
\newcommand{\sonst}{\text{sonst:~}}
\newcommand{\beliebig}{\text{~beliebig}}
\newcommand{\realSet}{\mathbb{R}}
""")

MARK_LENGTH = 0.75


# --- data model -------------------------------------------------------------

@dataclass
class Column:
    """a column of a Row with its own width"""
    items: Sequence["Item"]
    width: float | None = None


@dataclass
class Row:
    """blocks side by side, played from left to right"""
    columns: Sequence["Column | Sequence[Item]"]
    column_width: float = 4


@dataclass
class Begin:
    """start of a block which vanishes later"""
    name: str


@dataclass
class Vanish:
    """fades out everything since Begin(name) and frees its space.
    Begin and Vanish must be in the same list.
    """
    name: str


type Item = (
    str                                 # one line, '#...' is a comment
    | tuple[str, Sequence["Item"]]      # decoration line and its body
    | Row
    | Begin
    | Vanish
    | Callable[[], Any]                 # called where it stands
    | None                              # ignored
)


# --- layout (independent of Manim objects) ----------------------------------

type Point = tuple[float, float]        # (column, line)


@dataclass
class Step:
    """one line to typeset"""
    text: str
    position: Point
    mark: list[Point] | None


type Event = Step | Begin | Vanish | Callable[[], Any]


def layout(items: Sequence[Item], margin: float, start: Point, line: float,
           lead: Sequence[Point] = ()) -> Generator[Event, None, float]:
    """yields the events in playing order, returns the next free line

    Parameters
    ----------
    items : instructions of one block
    margin : column of the vertical mark lines of this block
    start : point where the first mark line starts
    line : line number of the first instruction
    lead : points drawn before the first mark line (branch of a column)
    """
    saved: dict[str, tuple[Point, float]] = {}
    for item in items:
        match item:
            case str(text) | (str(text), _):
                mark = None
                if not text.startswith('#'):
                    corner = (margin, line)
                    mark = [*lead, start, corner, (margin + MARK_LENGTH, line)]
                    lead = ()
                    start = corner
                yield Step(text, (margin + 1, line), mark)
                line += 1
                if not isinstance(item, str):
                    line = yield from layout(item[1], margin + 1,
                                             (margin + 1, line - 0.5), line)
            case Row(columns, default_width):
                x = margin
                bottom = line
                for i, column in enumerate(columns):
                    if not isinstance(column, Column):
                        column = Column(column)
                    if i == 0:
                        column_start, branch = start, lead
                    else:       # branch off the parent's line, above the row
                        column_start = (x, line - 0.5)
                        branch = [(margin, line - 0.5)]
                    end = yield from layout(column.items, x, column_start,
                                            line, branch)
                    bottom = max(bottom, end)
                    x += default_width if column.width is None else column.width
                line = bottom
                lead = ()
            case Begin(name):
                saved[name] = (start, line)
                yield item
            case Vanish(name):
                if name not in saved:
                    raise ValueError(f"Vanish({name!r}) without Begin in the same list")
                yield item
                start, line = saved.pop(name)
            case None:
                pass
            case _ if callable(item):
                yield item
            case _:
                raise TypeError(f"Invalid instruction: {item!r}")
    return line


# --- Manim ------------------------------------------------------------------

@dataclass(frozen=True)
class Grid:
    origin: NDArray
    scale: float = 1

    def point(self, column: float, line: float) -> NDArray:
        return self.origin + self.scale * (column * RIGHT + line * DOWN)


class ProcedureScene(Scene):
    def play_procedure(self, title: str, parameter: str,
                       instructions: Sequence[Item],
                       position: NDArray, scale: float = 1,
                       font_size: float | None = None) -> None:
        r"""typesets and animates a whole procedure

        Parameters
        ----------
        title, parameter : head of the procedure
        instructions : body, usually ending with r"\qed"
        position : scene point of the title (left edge)
        scale : size of one grid unit
        font_size : overrides the font size of STYLE.label
        """
        grid = Grid(position, scale)
        self.play(
            FadeIn(self._label(title, grid.point(0, 0), font_size)),
            FadeIn(self._label(parameter, grid.point(1.25, 1), font_size)),
        )
        self.play_instructions(instructions, grid, font_size)

    def play_instructions(self, instructions: Sequence[Item], grid: Grid,
                          font_size: float | None = None) -> None:
        shown: list[VGroup] = []        # one group per visible line
        begins: dict[str, int] = {}

        for event in layout(instructions, margin=1, start=(1, 0.5), line=2):
            match event:
                case Step(text, position, mark):
                    label = self._label(text, grid.point(*position), font_size)
                    group = VGroup(label)
                    animations = [FadeIn(label)]
                    if mark is not None:
                        polyline = VMobject(**STYLE.algorithms_decorate.to_dict())
                        polyline.set_points_as_corners(
                            [grid.point(*p) for p in mark])
                        group.add(polyline)
                        animations.insert(0, Create(polyline, rate_func=linear))
                    self.play(Succession(*animations))
                    shown.append(group)
                case Begin(name):
                    begins[name] = len(shown)
                case Vanish(name):
                    first = begins.pop(name)
                    if shown[first:]:
                        self.play(*[FadeOut(g) for g in shown[first:]])
                        del shown[first:]
                case _:
                    event()

    def _label(self, text: str, position: NDArray,
               font_size: float | None) -> MathTex | Tex:
        style = STYLE.label.to_dict()
        if font_size is not None:
            style["font_size"] = font_size
        if text.startswith('#'):
            label = Tex(text[1:], tex_template=ib_template, **style)
        else:
            label = MathTex(text, tex_template=ib_template, **style)
        return label.move_to(position, aligned_edge=LEFT)