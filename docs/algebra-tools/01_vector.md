# The class `Vector`

(Section 22. Class vector)

## Creating a Vector

```python
>>> import manim_euclid as e
>>> pA = e.Point(1, 2); pB = e.Point(3, 4.5)
>>> v1 = e.Vector(pA, pB)
```

## Attributes of Vector

| Attributes | Reference                 |
|------------|---------------------------|
| tail       | Tail                      |
| head       | [Head](#attribute-head)   |
| type       | [Type](#attribute-type)   |
| slope      | [Slope](#attribute-slope) |
| z          | z                         |
| dx         | dx                        |
| dy         | dy                        |
| norm       | Norm                      |
| mtx        | MTX                       |


### Attribute `head`

```python
>>> import manim_euclid as e 
>>> pO = e.Point(0, 0)
>>> pA = e.Point(0, 1)
>>> pB = e.Point(3, 4)
>>> pC = e.Point(1, 2)
>>> pD = e.Point(2, 1)
>>> u = e.Vector(pA, pB)
>>> v = e.Vector(pC, pD)
>>> w = u + v
>>> pE = w.head
```


### Attribute `type`

With previous data:

```python
u.type = 'vector' # doctest: +SKIP
```

### Attribute `slope`

```python
>>> import manim_euclid as e
>>> pA = e.Point(0, 1)
>>> pB = e.Point(3, 4)
>>> pC = e.Point(3, 2)
>>> pD = e.Point(4, 1)
>>> u = e.Vector(pA, pB)
>>> v = e.Vector(pC, pD)
>>> w = u + v
>>> pE = w.head
>>> print(f"(dx,dy) = ({w.dx} {w.dy})")
# TODO: Manim code to draw
```

### Attribute `z`

### Attribute `dx`

### Attribute `dy`

### Attribute `norm`

### Attribute `mtx`


