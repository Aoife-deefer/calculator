#!/bin/bash
set -e
cd "$(git rev-parse --show-toplevel)"
python3 -m pytest -v
