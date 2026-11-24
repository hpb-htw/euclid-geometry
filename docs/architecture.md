# Architecture

## [API] Principles

* A `Point` is represented by a complex number in the complex plane.
* All other geometric types are built upon `Point` objects. 
  Therefore, their constructors take a list of `Point` objects as an argument.
* If a geometric type can also be constructed from other parameters, 
  it should provide static or class methods that convert those parameters into the `Point` objects required by its constructor.

This design facilitates the implementation of point-based transformations, 
such as rotation around a point or reflection across a line.

## [API] Relation between Geometric object

Python supports neither forward declarations as in C/C++ nor access to objects inside packages as in Java.
This can sometimes lead to circular dependencies between geometric classes.

For this reason, calculations of relations and intersection points between geometric classes are 
implemented in `intersection.py`.

The position of a `Point` relative to another geometric object should be implemented as the method<br/> 
`position(pt: Point) -> PointPosition`<br/> 
of the respective geometric class.

Since the geometric class already imports `Point` as a dependency, it can also import `PointPosition` from `Point.py`.

This is consistent with the existing method <br/> 
`identity(other: Point) -> bool`,<br/>
which determines the position of one `Point` relative to another.


The same rule is applied to relation of geometric object of same type.
Each geometric class implements a method<br/>
`relation(self, other:<same class>) -> ...` and <br/>
`intersect(self, other:<same class>) -> Sequence[Point]`<br/>
of the same type.

## [SPI] Shapes

The internal data structure across over all modules are `Point` and Shapes.
Don't use the shape classes such as `Line`, `Circle` to exchange data across modules inside 
package `euclid_geometry`. They are external API for users of this package.

Shapes are NamedTupel. A Shape is composed by Points that define a geometric shape.
All Shapes are defined in a file `shape.py`.

Algebraic calculation is performed based on Points, Shapes and also data structures of them, 
and is implemented in files `{shape}_fn.py`.
For example some functions for Line are implemented in `line_fn.py`, 
other functions for Circle are implemented in `circle_fn.py`.

Because `shape.py` depends only on `Point.py`, it can be imported in each `{shape}_fn.py`.
The use of Shape makes signatures of functions easier to read.
For example

```python
# without Shape:
def projection(pa:Point, pb:Point, pt: Point):
    return Point(...)
# with Shape:
def projection(l:LineShape, pt:Point):
    pa,pb = l
    # use pa and pb to calculate projection of pt on l=(a,b)
    return Point(...)
```

## Rules of thumbs

0. Use only Points, Shapes and data structures of them as currency across modules.
1. Calculate functions should be pure functions.
2. If a function should belongs to public API: 
   Place it in `mathtools.py` or `aux.py` and expose it in `__init__.py`
3. If a function should **not** belongs to public API, but should be used across modules of this package:
   3.1. Place it in one of `{shape}_fn.py` of in `shape.py` if it causes cyclic dependencies.
   3.2. Prefix it with an underscore (`_`).
   
### To define a new geometric shape

**(!Work in process!)**

1. Define the Shape in the `shape.py` file:

```python
# file: shape.py
# triangle
class TriangleShape(NamedTuple):
    pA: Point
    pB: Point
    pC: Point
```

2. Define a new class in a file `{shape}.py`:

```python
# file: triangle
class Triangle:
    def __init__(pA:Point, pB: Point, pC:Point):
        # ....
```

The argument list of `__init__` must match the elements of Shape, so that this call is valid:

```python
abc = TriangleShape(pA, pB, pC)
tABC = Triangle(*abc) # this is the same as Triangle(pA, pB, pC)
```
