# python-app-template

Template for a Python application, based on [renamarr](https://github.com/hollanbm/renamarr).

- [uv](https://docs.astral.sh/uv/) for dependencies and the virtual environment
- [Ruff](https://docs.astral.sh/ruff/) for linting and formatting, installed from `pyproject.toml`
- [ty](https://docs.astral.sh/ty/) for type checking, installed from `pyproject.toml`
- [pytest](https://pytest.org/) with 100% line and branch coverage enforced
- [mise](https://mise.jdx.dev/) for every tool version (Python, uv, prek, hadolint, actionlint) and task, locally and in CI
- [prek](https://github.com/j178/prek) for checks on commit
- A multi-stage `Dockerfile` that runs as a non-root user
- GitHub Actions for tests, lint, type checks, dependency audit and repository checks
- [Renovate](https://docs.renovatebot.com/) for dependency updates

## Use this template

1. Click **Use this template** on GitHub, or run `gh repo create <owner>/<name> --template bholland-bh/python-app-template`.
2. Rename `python-app-template` in `pyproject.toml`, then run `uv lock`.
3. Replace the sample code in `src/` and `tests/`, and replace this README.
4. Install the Renovate GitHub App on the new repository.

## Setup

```shell
mise install
mise run sync
prek install
```

## Common tasks

| Task               | Command                 |
| ------------------ | ----------------------- |
| Run the app        | `mise run app`          |
| Run tests          | `mise run test`         |
| Lint               | `mise run lint`         |
| Type check         | `mise run typecheck`    |
| Run all checks     | `mise run check`        |
| Audit dependencies | `mise run audit`        |
| Build the image    | `mise run docker-build` |

Use `uv add` and `uv remove` to change dependencies. Do not edit `uv.lock` by hand.
