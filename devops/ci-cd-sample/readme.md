# Folder-Scoped GitHub Actions CI/CD

## Overview

This directory contains the project files and documentation for a folder-scoped CI/CD and MLOps setup in the `pandas-python-csv` multi-project repository. The Python automation workflow checks code with linting and unit tests; the current tests cover arithmetic helpers, not CSV parsing.

The pipeline is being structured after reviewing a GitHub Actions walkthrough covering workflow triggers, developer workflows, unit testing, and GitHub-hosted versus self-hosted runners. This work is in progress and does not represent production deployment sign-off.

## Repository & Workflow Layout

GitHub Actions discovers repository workflows from the root `.github/workflows/` directory. The `devops/ci-cd-sample/` directory holds this project's source, tests, and documentation; a workflow stored only in its nested `.github/workflows/` directory is not discovered by GitHub Actions.

- `.github/workflows/ci-cd-pipeline.yml` is the active repository workflow, named `CI - ci-cd-pipeline`.
- `devops/ci-cd-sample/.github/workflows/unitttest.yml` is a nested workflow file and is not discovered from that location.
- `devops/ci-cd-sample/src/math_operations.py` contains the arithmetic helpers.
- `devops/ci-cd-sample/tests/test_operations.py` contains their unit tests.
- `devops/ci-cd-sample/readme.md` documents this scoped setup.

## Trigger & Testing Scope

The `CI - ci-cd-pipeline` workflow runs on pushes and pull requests targeting `main` when changes match `devops/ci-cd-sample/**` or `.github/workflows/ci-cd-pipeline.yml`. It can also be started manually with `workflow_dispatch`.

The job runs on Python 3.10 and installs `pytest` and `flake8`, plus dependencies from an optional requirements file when present. It runs Flake8 checks and the tests in `tests/test_operations.py`. Add CSV-specific unit tests here when CSV processing is introduced.

## Runners & Deployment Readiness

CI currently uses the GitHub-hosted `ubuntu-latest` runner. No self-hosted runner is configured. The workflow does not deploy or release artifacts. A deployment target and authentication strategy have not been selected; any proposed target, secret, or credential is a placeholder until approved and configured.

Keep any future deploy or release job separate from pull-request CI. Before enabling it, define the target, use a protected GitHub environment, and prefer OIDC-based authentication over stored cloud credentials. Production readiness has not been signed off.

## Verification Checklist

- Confirm push and pull-request runs are limited to `main` and the documented paths.
- Confirm manual runs are available through `workflow_dispatch`.
- Check the workflow run uses Python 3.10 on `ubuntu-latest`.
- Review the Flake8 and pytest results; expand unit-test coverage when CSV behavior is added.
- Keep deployment disabled until its target, authentication, and environment protections are defined and reviewed.

## Local Commands

Run these commands from `devops/ci-cd-sample/` with Python available:

```bash
python -m pip install flake8 pytest
python -m flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
python -m pytest tests/test_operations.py
```
