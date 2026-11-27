#!/bin/bash

RED='\033[0;31m'
NC='\033[0m'   # no color

# remove caches
echo -e "${RED}Remove python caches${NC}"
rm -rfv dist build .pytest_cache .ruff_cache .cache
find . -type d -name __pycache__ -exec rm -rf {} +

# remove coverage
echo -e "${RED}Remove coverage${NC}"
find . -type d -name htmlcov -exec rm -rf {} +
find . -type f -name '.coverage' -exec rm -f {} +

# remove images
echo -e "${RED}Remove generated images${NC}"
find . -type d -name zzz-media -exec rm -rf {} +
find . -type d -name media -exec rm -rf {} +

# remove site
echo -e "${RED}Remove site${NC}"
rm -rf site
