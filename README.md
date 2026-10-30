# Euclid Geometry

## Quickstart (developer)

Make sure tests run well:

```bash
uv sync --all-packages      # setup local development environment:
                            #  * create a new .venv  
                            #  * download all dependencies 
uv run pytest               # run all test 
```

Create PyPi-ready packages:

```bash
uv build --all-packges
```

Publish on PyPi

```bash
# in test
uv publish --publish-url https://test.pypi.org/legacy/
# in productive
uv publish
```


