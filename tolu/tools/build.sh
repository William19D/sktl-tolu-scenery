#!/bin/zsh
# Layout, objects and models:  zsh tolu/tools/build.sh [arguments of apt.py build]
cd "$(dirname "$0")/../.." && python3 tolu/tools/plan.py airport-scenery/scripts tolu/airport.json && python3 tolu/tools/place.py airport-scenery/scripts tolu/airport.json &&
python3 airport-scenery/scripts/apt.py validate tolu | grep -v TODO && python3 airport-scenery/scripts/apt.py build tolu "$@" 2>&1 | grep -v "cameras:" | cut -c1-230
