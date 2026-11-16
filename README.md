# Euclid Geometry

## Quickstart (developer)

Make sure tests run well:

```bash
uv sync --all-packages      # setup local development environment:
                            #  * create a new .venv  
                            #  * download all dependencies 
uv run pytest -x --cov --cov-report=html
                            # this also create images 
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


