from contextlib import contextmanager
from contextvars import ContextVar
from copy import deepcopy
from dataclasses import dataclass, field, fields, is_dataclass, asdict, replace
from typing import Any, Final, Self, get_type_hints, Iterator, Mapping

import manim as mm


class _FromDict:
    """Variant 2: ignore unknown keys, recurse into nested dataclasses."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> Self:
        hints = get_type_hints(cls)
        kwargs = {}
        for f in fields(cls):  # type: ignore[arg-type]
            if f.name not in d:
                continue
            value, tp = d[f.name], hints[f.name]
            if is_dataclass(tp) and isinstance(value, dict):
                value = tp.from_dict(value)
            kwargs[f.name] = value
        return cls(**kwargs)

    def items(self) -> Iterator[tuple[str, Any]]:
        """Shallow: (name, value) for each field, nested styles stay objects."""
        for f in fields(self):  # type: ignore[arg-type]
            yield f.name, getattr(self, f.name)

    def to_dict(self, *, exclude: tuple[str, ...] = ()) -> dict[str, Any]:
        """Recursive copy as plain dicts, optionally skipping top-level fields."""
        return {k: v for k, v in asdict(self).items() if k not in exclude}



#@dataclass(frozen=True)
@dataclass()
class SceneStyle(_FromDict):
    background_color: str = "#CCCCCC"


#@dataclass(frozen=True)
@dataclass()
class DotStyle(_FromDict):
    """STYLE for points"""
    fill_color: mm.ManimColor = mm.WHITE
    stroke_color: mm.ManimColor = mm.BLACK
    stroke_width: float = 1
    radius: float = 0.025


#@dataclass(frozen=True)
@dataclass()
class MeStyle(_FromDict):
    """extend line to the relative length"""
    add: float = 0.2


#@dataclass(frozen=True)
@dataclass()
class ClineStyle(_FromDict):
    """STYLE for construction line (most lines are construction line)"""
    fill_color: mm.ManimColor = mm.TEAL_C
    stroke_color: mm.ManimColor = mm.TEAL_C
    stroke_width: float = 2
    me: MeStyle = field(default_factory=MeStyle)


#@dataclass(frozen=True)
@dataclass()
class LabelStyle(_FromDict):
    color: mm.ManimColor = mm.BLACK
    font_size: int = 24


#@dataclass(frozen=True)
@dataclass()
class AxisStyle(_FromDict):
    stroke_width: float = 0.8
    stroke_color: mm.ManimColor = mm.BLACK
    font_size: int = 24
    decimal_number_config: dict[str, Any] = field(
        default_factory=lambda: {"color": mm.BLACK}
    )
    include_ticks: bool = True


#@dataclass(frozen=True)
@dataclass()
class BackgroundLineStyle(_FromDict):
    stroke_color: mm.ManimColor = mm.BLACK


#@dataclass(frozen=True)
@dataclass()
class Style(_FromDict):
    scene: SceneStyle = field(default_factory=SceneStyle)
    dot: DotStyle = field(default_factory=DotStyle)
    cline: ClineStyle = field(default_factory=ClineStyle)
    label: LabelStyle = field(default_factory=LabelStyle)
    axis: AxisStyle = field(default_factory=AxisStyle)
    background_line_style: BackgroundLineStyle = field(default_factory=BackgroundLineStyle)


_current: ContextVar[Style] = ContextVar("style", default=Style())


class _StyleProxy:
    """Forwards attribute access to the currently active Style."""

    def __getattr__(self, name: str) -> Any:
        return getattr(_current.get(), name)

    def __repr__(self) -> str:
        return repr(_current.get())


STYLE: Final[Style] = _StyleProxy()  # type: ignore[assignment]


def merge(base: Any, overrides: Mapping[str, Any]) -> Any:
    """Return a copy of dataclass `base` with `overrides` deep-merged in."""
    hints = get_type_hints(type(base))
    names = {f.name for f in fields(base)}
    changes: dict[str, Any] = {}
    for key, value in overrides.items():
        if key not in names:
            raise KeyError(f"{type(base).__name__} has no field {key!r}")
        current = getattr(base, key)
        if is_dataclass(hints[key]) and isinstance(value, Mapping):
            changes[key] = merge(current, value)          # recurse
        elif isinstance(current, dict) and isinstance(value, Mapping):
            changes[key] = {**current, **value}           # merge plain dicts
        else:
            changes[key] = value
    return replace(base, **changes)

@contextmanager
def styling(style: Mapping[str, Any]) -> Iterator[Style]:
    """customize styling. Usage:

    ```python
    >>> from manim_euclid import Style, STYLE
    >>> custom = Style()
    >>> custom.dot.radius = 0.05
    >>> print(STYLE.dot.radius)        #
    0.025
    >>> with styling(custom):
    ...     print(STYLE.dot.radius, STYLE.axis.font_size)
    ...     # customized value for dot.radius, but default value for axis.font_size
    0.05 24
    >>>
    ```

    """
    effective = deepcopy(merge(_current.get(), style))
    token = _current.set(effective)
    try:
        yield effective
    finally:
        _current.reset(token)