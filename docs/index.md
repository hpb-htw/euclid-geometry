# Euclid Geometry


!!! warning "Draft version"
    These packages are in **Draft** stage.

This package implements a 2D geometry engine designed to make it easier to
construct classical Euclidean figures.
The constructions can be rendered with [PyCairo](https://pycairo.readthedocs.io/en/latest/)
(static images) or [Manim](https://www.manim.community/)
(animations and static images).
In parallel, the package `manim-euclid` is being developed, which bridges the gap to the Manim API.

Euclid Geometry is heavily inspired by the excellent LaTeX package
[tkz-elements](https://ctan.org/pkg/tkz-elements) by Alain Matthes (al-ma-dev) and is essentially
a port of it to Python. Thanks to the thorough documentation of
tkz-elements, the port can be carried out reliably.

The examples in the following sections come from the documentation of
tkz-elements and have been reimplemented here in Python.

* Geometry core


## Origin and License

The source code of Euclid Geometry is licensed under the MIT License (see `LICENSE.md`).

Parts of this project are derived from [tkz-elements](https://ctan.org/pkg/tkz-elements)
(the concept, a large part of the API design, and the examples from the documentation).
tkz-elements is licensed under the LaTeX Project Public License 1.3c. The terms of the
LPPL continue to apply to these parts; see `THIRD_PARTY.md` for details.

tkz-elements is licensed under the
[LaTeX Project Public License (LPPL), Version 1.3c](https://www.latex-project.org/lppl/lppl-1-3c/).