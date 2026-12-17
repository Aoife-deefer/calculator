# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.
## 1. Starting point and Git review

- Starting commit: 1386b9b1f75b3d0614c1de9d739a07a9d6fc8fdf
- Reused lab files, tests and examples: calculator.py, coursework provided files, test_calculator.py
- Feature branch and PR: 
- Self-review: cw-batch-extension

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: test_caluclate add,multiply,divide,subtract calculations
- Expected result and actual failure:
 unknown operation was supposed to produce corrisponding error code when testing unknown operation and unknown operation priority, it produces an ok result
- Before/fix commits: 24c23822af7ac22f0c4084cdca73ff137da5604f
- Failing/passing local runs: python3 -m pytest -vv > evidence./local-before.txt 2>&1
- Failing/passing CI runs: 736a5ea3b21241f42b009a5139a58c19dc99cbac,https://github.com/Aoife-deefer/calculator/pull/21/changes/736a5ea3b21241f42b009a5139a58c19dc99cbac 
- CI diagnosis: logging of errors and evidence, Triggered via pull request 12 minutes ago
@Aoife-deeferAoife-deefer
opened
cw-batch-extension
Status Failure
Total duration 10s- Cause and implementation fix: hadnt created the check decimal point section or the check operation section - fixed push - 2f104933bdecaf0eb2d9630061be28f26f7a1445

## 3. Repeatable checks and local hook

- Common check script: script/check.sh
- Prerequisites and hook installation:checks before exicution to see if pytest is correctly ran, in hook-precommit
- Blocked commit attempt:b93e4ec fix of intentional bug 952b3d8 pre commit failure and recovary change the test calculater function to assert an invalid number error to an invalid operator check
- Permitted commit after the fix: b7ffcaa (HEAD -> cw-batch-extension) after fixed commit
bc54b49
- Hook limitations and independent CI checks: other developers may not have the hook installed, they also could fail locally but pass in a diffrent location, so even if someone by pases the hook github actions should still run the check.sh

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [commands and saved output/diagnostic paths]
- Container build/run commands and image tag: [README reference or commands]
- Input/output transfer: [how files enter and leave the container]
- Mixed-run interpretation: [summary, one error and later successful records]
- Python version and Docker environment: [what you used]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: https://github.com/Aoife-deefer/calculator/actions/runs/50176535166
- Test gate, image build and smoke-test outcomes: Emulate Docker CLI using podman. Create /etc/containers/nodocker to quiet msg.
Processed 4 records: 4 succeeded, 0 failed.
- Smoke fixture and expected-output check: Emulate Docker CLI using podman. Create /etc/containers/nodocker to quiet msg.
Processed 4 records: 4 succeeded, 0 failed.
test passed

- Failure handling: there is a diffrence between actual and expected docker meaning somthing has gone wrong with the docker building so ci stops

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
