import inspect
from manim import MathTex

seen = {}
for cls in MathTex.__mro__:
    init = cls.__dict__.get("__init__")
    if cls is object or init is None:
        continue
    for name, p in inspect.signature(init).parameters.items():
        if name == "self" or p.kind in (p.VAR_POSITIONAL, p.VAR_KEYWORD):
            continue
        seen.setdefault(name, p.default)   # the most derived class wins

for name, default in seen.items():
    ann = "Any" if default is inspect.Parameter.empty else type(default).__name__
    print(f"    {name}: {ann} = {default!r}")