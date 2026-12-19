from dataclasses import dataclass, field
from manim import ManimColor

# private class
@dataclass(init=False)
class ColorData:
    color_objects: list[str]
    color_deco: list[str]
    def __init__(self, color_objects, color_deco):
        self.color_objects = color_objects
        self.color_deco = color_deco

@dataclass
class ColorBrewer:
    """Collection of [Color Brewer 2](https://colorbrewer2.org/#type=qualitative&scheme=Set3&n=8) Color Schemata.
    They are named as `GINGER`, `ANNA`, `SANDRA`, `NICOLE`, `EMILY`, `YULIA`, `KATHIE`, `DANA`.
    The default schema is `ANNA`.

    To use them, one can call 

    ```python
    use_color_scheme(ColorBrewer().SANDRA)
    ```
    See also [`use_color_scheme`][manim_euclid.use_color_scheme]
    """
    GINGER: ColorData = field(default_factory = lambda: ColorData(
        color_objects= ['#7fc97f','#beaed4','#fdc086','#ffff99','#386cb0','#f0027f','#bf5b17','#555555'],
        color_deco = ["#172f46", "#ee0000", "##55aaff", "#FAFAFA"] # #FFFFFF #555555
    ))    
    ANNA: ColorData = field(default_factory = lambda: ColorData(
        color_objects= ['#1b9e77','#d95f02','#7570b3','#e7298a','#66a61e','#e6ab02','#a6761d','#666666'],
        color_deco = ["#F5F5F5", "#ee0000", "#FFFFFF", "#000000"] # DONE
    ))
    SANDRA: ColorData = field(default_factory = lambda: ColorData(
        color_objects= ['#a6cee3','#1f78b4','#b2df8a','#33a02c','#fb9a99','#e31a1c','#fdbf6f','#ff7f00'],
        color_deco = ["#F0F0F0", "#ee0000", "#FFFFFF", "#000000"] # DONE
    ))
    NICOLE: ColorData = field(default_factory = lambda: ColorData(
        color_objects= ['#fbb4ae','#b3cde3','#ccebc5','#decbe4','#fed9a6','#ffffcc','#e5d8bd','#fddaec'],
        color_deco = ["#777777", "#ee0000", "#FFFFFF", "#000000"]
    ))
    EMILY: ColorData = field(default_factory = lambda: ColorData(
        color_objects= ['#b3e2cd','#fdcdac','#cbd5e8','#f4cae4','#e6f5c9','#fff2ae','#f1e2cc','#cccccc'],
        color_deco = ["#777777", "#ee0000", "#FFFFFF", "#000000"]
    ))
    YULIA: ColorData = field(default_factory = lambda: ColorData(
        color_objects= ['#e41a1c','#377eb8','#4daf4a','#984ea3','#ff7f00','#ffff33','#a65628','#f781bf'],
        color_deco = ["#F5F5F5", "#ee0000", "#FFFFFF", "#000000"] # DONE
    ))
    KATHIE: ColorData = field(default_factory = lambda: ColorData(
        color_objects= ['#66c2a5','#fc8d62','#8da0cb','#e78ac3','#a6d854','#ffd92f','#e5c494','#b3b3b3'],
        color_deco = ["#F5F5F5", "#ee0000", "#FFFFFF", "#000000"] # DONE
    ))
    DANA: ColorData = field(default_factory = lambda: ColorData(
        color_objects= ['#8dd3c7','#ffffb3','#bebada','#fb8072','#80b1d3','#fdb462','#b3de69','#fccde5'],
        color_deco = ["#000000", "#ee0000", "#808080", "#FCCDE5"] # DONE
    ))

OBJECTS = ['line', 'circle', 'vector', 'polygon', 'ellipse', 'parable', 'hyperbole', 'compass']
DECORATIONS = ['bg', 'emph', 'dot_fill', 'dot_stroke'] # dot_fill, dot_stroke

class LiveColor:
    """Behaves like the current color string of one object, even after the palette changes."""
    def __init__(self, scheme, name):
        self._scheme = scheme
        self._name = name

    @property
    def value(self):
        return self._scheme._values[self._name]

    @property
    def name(self):
        return self._name

    def get_hex(self):
        return self.value

    def __eq__(self, other):
        if isinstance(other, LiveColor):
            other = other.value
        return self.value == other

    def __hash__(self):
        return hash(self.value)

    def __str__(self):
        return self.value

    def __repr__(self):
        return f"LiveColor({self._name!r}: {self.value!r})"

    def __format__(self, spec):
        return format(self.value, spec)


class ColorScheme:
    def __init__(self, names:list[str], palette:list[str]):
        self._values = {}
        self._live = {n: LiveColor(self, n) for n in names}
        self.use(palette)

    def use(self, palette:list[str]):
        if len(palette) < len(self._live):
            raise ValueError(f"Palette needs at least {len(self._live)} colors, got {len(palette)}")
        self._values = dict(zip(self._live, palette))

    def __getattr__(self, name:str):
        try:
            return self.__dict__['_live'][name]
        except KeyError:
            raise AttributeError(name) from None

