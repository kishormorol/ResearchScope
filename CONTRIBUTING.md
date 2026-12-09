# Contributing to ResearchScope

Thank you for your interest in contributing! Here are some guidelines to help you get started.

## Getting Started

### 1. Clone without the history

The repository is about 1.9 GB because the generated site data in `site/data/` is committed after
every pipeline run. You do not need that history. Fork the repository, then clone your fork with
a partial clone, which fetches file contents only for the commit you check out:

```bash
git clone --filter=blob:none https://github.com/<you>/ResearchScope.git
cd ResearchScope
```

That still checks out about 230 MB of current files, mostly `site/data/` and the demo videos in
`docs/`. For a checkout of about 20 MB that is enough to run every test, use a sparse clone:

```bash
git clone --filter=blob:none --sparse https://github.com/<you>/ResearchScope.git
cd ResearchScope
git sparse-checkout set --no-cone '/*' '!/docs/' '!/site/data/' \
  '/site/data/conferences.json' '/site/data/journal_recommender.json' '/site/data/papers.json'
```

The three JSON files are read by `tests/test_benchmark_venues.py` and
`tests/test_conference_recommender_data.py`; without them those tests fail with
`FileNotFoundError`.

### 2. Work in `src/` and `backend/`

| Directory | What it is |
|---|---|
| `src/` | The pipeline that builds the site: connectors, dedup, tagging, scoring, sitegen. Most issues are here. |
| `backend/` | The FastAPI API (search, accounts, chat with a paper). |
| `site/` | The static frontend served on GitHub Pages. |
| `tests/` | pytest suite for all of the above; `tests/frontend/` holds Node tests for the site JavaScript. |
| `researchscope/` | The older stand-alone CLI prototype published on PyPI. Nothing in `src/` or `backend/` imports it. Do not add features here unless an issue asks for it. |

### 3. Install and run the tests

You need Python 3.10 or newer (CI uses 3.11) and Node.js on your `PATH` for the frontend tests.
No PostgreSQL database, API key or `.env` file is needed.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt -r backend/requirements.txt pytest
python -m pytest tests/ --ignore=tests/test_storage.py -q
```

`tests/test_storage.py` covers the CLI prototype and needs `tinydb`. To run it too, install the
prototype with `pip install -e ".[dev]"`. Note that `pip install -e .` installs only the
`researchscope/` prototype, not the pipeline's dependencies.

### 4. Branch

```bash
git checkout -b fix/short-description
```

## Code Style

- This project uses [Ruff](https://docs.astral.sh/ruff/) for linting and formatting.
- Run `ruff check` on the files you changed before committing. The existing code is not lint-clean
  yet, so do not reformat files you are not otherwise changing.
- All public functions and classes must have docstrings.
- Type hints are required for all function signatures.

## Tests

- All new features must be accompanied by tests in the `tests/` directory.
- Run the suite as in [Getting Started](#3-install-and-run-the-tests):

  ```bash
  python -m pytest tests/ --ignore=tests/test_storage.py -q
  ```

- Aim for at least 80 % coverage on new code.

## Pull Request Process

1. Ensure all tests pass and `ruff check` is clean on the files you changed.
2. Update the `README.md` if your change affects user-facing behaviour.
3. Open a pull request against `main` and fill in the pull request template, including the AI-use
   line.
4. A maintainer will review your PR and may request changes before merging.

## Using AI tools

AI tools are allowed; read the [AI policy](AI_POLICY.md) before you open an issue, pull request or
GSoC proposal.

## Reporting Issues

Please open a GitHub Issue with:
- A clear, descriptive title.
- Steps to reproduce the problem.
- Expected vs. actual behaviour.
- Your Python version and OS.

## Code of Conduct

Be respectful and constructive. We follow the [Contributor Covenant](https://www.contributor-covenant.org/); see [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
