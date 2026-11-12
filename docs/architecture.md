# Architecture

## Principles

* A `Point` is represented by a complex number in the complex plane.
* All other geometric types are built upon `Point` objects. 
  Therefore, their constructors take a list of `Point` objects as an argument.
* If a geometric type can also be constructed from other parameters, 
  it should provide static or class methods that convert those parameters into the `Point` objects required by its constructor.

This design facilitates the implementation of point-based transformations, 
such as rotation around a point or reflection across a line.

## Relation between Geometric object

Python supports neither forward declarations as in C/C++ nor access to objects inside packages as in Java.
This can sometimes lead to circular dependencies between geometric classes.

For this reason, calculations of relations between geometric classes are implemented in `relation.py`.
Similarly, intersection calculations between geometric classes are implemented in `intersection.py`.

The position of a `Point` relative to another geometric object should be implemented as the method<br/> 
`position(pt: Point) -> PointPosition`<br/> 
of the respective geometric class.

Since the geometric class already imports `Point` as a dependency, it can also import `PointPosition` from `Point.py`.

This is consistent with the existing method <br/> 
`identity(other: Point) -> bool`,<br/>
which determines the position of one `Point` relative to another.


The same rule is applied to relation of geometric object of same type.
Each geometric class implements a method<br/>
`relation(self, other:...) -> ...` and <br/>
`intersect(self, other:...) -> set[Point]`<br/>
of the same type.




