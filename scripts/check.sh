#!/bin/bash
set -e
cd "$(git rev-parse --show-top-level)"
python3 -m pytest -v
