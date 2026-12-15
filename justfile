RED := '\033[0;31m'
NC := '\033[0m'   # no color

# Default command
default:
    @just --list

# Environment
setup:
    uv sync --all-groups

# Development
test: test-manim-euclid test-euclid-geometry

test-manim-euclid:
    uv run --env-file .env pytest packages/manim-euclid

test-euclid-geometry: test-manim-euclid
    uv run --env-file .env pytest tests

lint:
    uv run ruff check .

images:
    uv run --env-file .env pytest docs/examples
    
docs: images
    uv run zensical build

build: test
    uv build

clean: clean-caches clean-coverage clean-images clean-sites

clean-caches:
    @echo "{{RED}}Remove python caches{{NC}}"
    rm -rf dist build .pytest_cache .ruff_cache .cache
    find . -type d -name __pycache__ -exec rm -rf {} +

clean-coverage:
    @echo "{{RED}}Remove coverage{{NC}}"
    find . -type d -name htmlcov -exec rm -rf {} +
    find . -type f -name '.coverage' -exec rm -f {} +

clean-images:
    @echo "{{RED}}Remove generated images{{NC}}"
    find . -type d -name zzz-media -exec rm -rf {} +
    find . -type d -name media -exec rm -rf {} +

clean-sites:
    @echo "{{RED}}Remove site{{NC}}"
    rm -rf site

# release
all: test docs build
