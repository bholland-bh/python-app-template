# Coding Agent Instructions

Guidance on how to navigate and modify this codebase.

## Code Change Requirements

- Run tools through mise (`mise run <task>` or `mise exec -- <command>`).
- Use the uv CLI for all dependency and project changes. Do not edit `uv.lock` directly.
- Whenever code is changed:
  - ensure all prek checks pass or are skipped (`prek`)
  - Newly added code must keep 100% line and branch coverage.
- When running ad-hoc Python, use `uv run python` so the project venv and pinned dependencies are active.
- Update README.md whenever behaviour or feature changes are introduced.
- Diagnose bugs before patching: reproduce minimally to find the exact cause before changing code.

## Version pins

Tool versions live in `mise.toml` and `mise.lock`. Change a version in `mise.toml`, then run `mise run lock`. Use mise for every tool except ruff and ty, which are dev dependencies in `pyproject.toml` and run with `uv run`.

If the uv version changes, change it in all of these files:

- `Dockerfile`
- `pyproject.toml`
- `mise.toml`

Change the ruff and ty versions in the `dev` group in `pyproject.toml` with `uv add --group dev`, never in `mise.toml`.

If the mise version changes, change `min_version` in `mise.toml` and `version` in the `mise-action` steps of the workflows.

## Project Structure

- **src/** - All application code lives here.
- **tests/** - Unit tests (pytest). Test modules are named after the src module they test, with a `test_` prefix.
- **pyproject.toml** - Project, dependency and tool configuration
- **mise.toml** - Tool versions and tasks
- **.pre-commit-config.yaml** - Linters and checks run by prek, each through `mise exec`

## Code Style

- Follow the [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html), including Google-style docstrings.
- Use type hints everywhere, as specific as possible. Do not cast. Keep `Any` to a minimum.
- Do not add `__init__.py` files in `tests/`. Test module names must be unique across the repo.
- Use modern Python syntax allowed by the minimum supported version (3.15).
- Keep comments to a minimum. Explain unavoidable code smells and temporary version pins only.

## Automated Tests

- Tests treat warnings as errors. Fix warnings raised by this repo.
- Use the `pytest-mock` `mocker` fixture for patching.
- Skip test docstrings and comments. Describe intent through test names and param ids.

## Docker

If you change `Dockerfile` or `docker-compose.yaml`, validate with `docker compose build`.
