# HW6 static analysis and tests

## black

Command `python -m black --check --diff src tests`

Exit code **0**

~~~~text
All done! ✨ 🍰 ✨
17 files would be left unchanged.
~~~~

## flake8

Command `python -m flake8 --extend-ignore=CCR001 src`

Exit code **0**

~~~~text
(no console output)
~~~~

## complexity

Command `python -m flake8 --select=CCR001 --max-cognitive-complexity=7 src`

Exit code **0**

~~~~text
(no console output)
~~~~

## pyrefly

Command `python -m pyrefly check --config pyrefly.toml --python-interpreter-path 'C:\Leon_labels\University\ОКИТ\HW6\.venv\Scripts\python.exe'`

Exit code **0**

~~~~text
 INFO Checking project configured at `C:\Leon_labels\University\ОКИТ\HW6\pyrefly.toml`
 INFO 0 errors
~~~~

## vulture

Command `python -m vulture src vulture_whitelist.py`

Exit code **0**

~~~~text
(no console output)
~~~~

## bandit

Command `python -m bandit -r src`

Exit code **0**

~~~~text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.10
Run started:2026-12-10 19:52:42.113350+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 479
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 3

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):
~~~~

## pytest

Command `python -m pytest -q`

Exit code **0**

~~~~text
........................................................................ [100%]
72 passed in 14.36s
~~~~

