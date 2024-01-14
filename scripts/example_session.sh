#!/usr/bin/env bash

set -euo pipefail

DB_PATH="${HOME}/.insight_studio_demo.json"

python -m insight_studio.cli --db "${DB_PATH}" add "Track weekend hacks" -t misc -t weekend
python -m insight_studio.cli --db "${DB_PATH}" list
