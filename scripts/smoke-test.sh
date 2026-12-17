#!/bin/bash
set -e
cd "$(git rev-parse --show-toplevel)"
mkdir -p smoke-results 
docker run  --rm -v "$PWD/smoke-results:/output" calculator:ci python3 batch_runner.py data/smoke.csv /output/smoke-actual.csv
diff -u  --strip-trailing-cr data/smoke-expected.csv smoke-results/smoke-actual.csv
echo "test passed"
