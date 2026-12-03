# COMP5700 Final Project

Docker CIS Extractor, Comparator, and Executor (ECE)

| Team member | Banner ID | University email |
| --- | --- | --- |
| Justin Evans | 904219399 | jme0043@auburn.edu |

Task 1 uses [Gemma 3 1B (`google/gemma-3-1b-it`)](https://huggingface.co/google/gemma-3-1b-it).

## Submission files

| Requirement | Files |
| --- | --- |
| Task 1 · Extract KDEs | `ece/extractor.py`, `ece/schema.py`, `PROMPT.md`, and `results/task-1/` (KDE YAMLs and LLM output logs) |
| Task 2 · Compare KDEs | `ece/comparator.py` and `results/task-2/` (element and requirement differences for each pair) |
| Task 3 · Scan Dockerfiles | `ece/executor.py` and `results/task-3/` (mapped rules and scan CSV for each pair) |
| Tasks 1–3 · Source entry point and tests | `main.py`, `ece/cli.py`, and `tests/test_project.py` |
| Task 4 · Setup, binary, and CI | `requirements.txt`, `install.py`, `ece.exe`, `.github/workflows/tests.yml`, and `results/task-4/test-results.txt` (local test log) |

## Run a PDF pair

Run these commands from the submission folder on Windows with Python 3.11 installed.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe install.py --hadolint
.\ece.exe --python .\.venv\Scripts\python.exe path\to\docker-cis-v0.pdf path\to\docker-cis-v1.pdf path\to\dockerfiles.zip --output runs\v0-v1 --fast-scan
```

Supply the two PDFs and the Dockerfile ZIP, extracted dataset directory, or individual Dockerfile. To load Gemma from Hugging Face, obtain access to the model and sign in with `.\.venv\Scripts\hf.exe auth login`. With downloaded weights, pass `--model-path path\to\gemma-3-1b-it`.

| Input | First PDF | Second PDF | Example `--output` |
| --- | --- | --- | --- |
| 1 | `docker-cis-v0.pdf` | `docker-cis-v1.pdf` | `runs/v0-v1` |
| 2 | `docker-cis-v0.pdf` | `docker-cis-v2.pdf` | `runs/v0-v2` |
| 3 | `docker-cis-v1.pdf` | `docker-cis-v2.pdf` | `runs/v1-v2` |
| 4 | `docker-cis-v1.pdf` | `docker-cis-v1.pdf` | `runs/v1-v1` |
| 5 | `docker-cis-v2.pdf` | `docker-cis-v2.pdf` | `runs/v2-v2` |

`ece.exe` is the Windows x64 PyInstaller build. It contains the project source and runs it with the selected virtual environment. On Linux, create a Python 3.11 virtual environment, run `python install.py --hadolint` and `python install.py --build`, then use `./ece-cli --python .venv/bin/python` with the same arguments.

## Tests

GitHub Actions runs the tests on pushes and pull requests and saves the `test-results` artifact. `python install.py --pull` pulls and runs the same tests locally after setup, including when the checkout is already up to date. A local `git pull` has no GitHub Actions event.

The saved Task 3 CSVs came from the original Hadolint 2.12.0 scan. Hadolint reported two unreadable Dockerfiles per pair. Setup installs Hadolint 2.14.0 for new runs.
