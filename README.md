#Calculator

A Python 3 calculator used from the Terminal, built step by step in SCCM4910.
## What it will do
Add, subtract, multiply and divide two numbers; display the result.
ERROR handling
unkown operator
invalid number
divsion by zero

invalid errors are rasied by the batch runner resulting in a failed test, preventing ci

## How to run it
Run: python3 calculator.py
Enter the first number, operator (+ - * /), then second number.
The program prints Result: followed by the answer.

the poject uses 3.11 python

run normal data - python3 batch_runner.py data/normal.csv results.csv
view: cat results.csv

run mixed - python3 batch_runner.py data/mixed.csv mixed-results.csv
view - cat mixed-results.csv

automating testing - ./scripts/check.sh
install pre commit hook - chmod +x hooks/pre-commit
chmod +x scripts/check.sh
git config core.hooksPath hooks

DOCKER
docker build -t calculator:1.2.0

run the normal dataset - mkdir -p docker-results
docker run --rm -v "$PWD/docker-results:/output" calculator:1.2.0 python3 batch_runner.py data/normal.csv /output/normal-results.csv
run the mixed dataset - docker run --rm -v "$PWD/docker-results:/output" calculator:1.2.0 python3 batch_runner.py data/mixed.csv /output/mixed-results.csv

view results - cat docker-results/[normal or mixed].csv

build ci image - docker build -t calculator:ci

run the smoke test - ./scripts/smoke-test.sh
compares actual container with expected csv

ci location .github/workflows/ci.yml
updated on push and pull

1. check out repository
2. set up python 3.11
3. install test dependacys
4. run shared checking script
5. build docker image
6. run docker smoke test

code Reuse and Ai declaration

used chatgpy - soley for dignose python errors and trouble shoot github actions
used w3schools - look up python solutions
