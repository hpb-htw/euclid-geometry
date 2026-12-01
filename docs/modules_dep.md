# Modules dependencies


``` mermaid
flowchart TD
  subgraph API
    point
    line
    circle
  end

  point --> point_fn;
  point --> matrix;
  vector --> point;
  vector --> matrix;

  shape --> point;

  line_fn --> point;
  line_fn --> shape;
  line --> point;
  line --> shape;
  line --> vector;
  line --> line_fn;
  line --> circle_fn;
  line --> point_fn;

  circle_fn --> line_fn;
  circle_fn --> point;
  circle_fn --> shape;
  circle --> shape;
  circle --> point;
  circle --> point_fn;
  circle --> line;
  circle --> circle_fn;

```

