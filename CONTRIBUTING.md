# Contributing

Thank you for considering contributing to this repository! Below are the conventions used to keep the codebase and git history clean and consistent.

## Commit Messages

This project follows the [Conventional Commits](https://conventionalcommits.org) specification to keep the git history readable and consistent.

### Format

```text
<type>: <short description in imperative mood>
```

* Keep the subject line under 72 characters.
* Do not use scopes (e.g., use `feat: add json parser`, not `feat(parser): add json parser`).

### Common Types

| Type | When to Use | Example |
| :--- | :--- | :--- |
| **`feat`** | Adding a new tool, command, or capability | `feat: add csv to markdown converter` |
| **`fix`** | Fixing a bug or broken behavior | `fix: handle empty input files without crashing` |
| **`docs`** | Updating `README.md`, `docs/`, or docstrings | `docs: add licensing rationale` |
| **`refactor`** | Restructuring code without changing behavior | `refactor: simplify argument parsing logic` |
| **`test`** | Adding or updating `pytest` tests | `test: add unit tests for date formatting` |
| **`build`** | Changing dependencies (`pyproject.toml`) or build setup | `build: add click dependency` |
| **`ci`** | Updating GitHub Actions or linter workflows | `ci: run ruff on pull requests` |
| **`chore`** | Routine repo maintenance (`.gitignore`, formatting) | `chore: update .gitignore for uv cache` |

For breaking changes or additional rules, refer to the full [Conventional Commits specification](https://conventionalcommits.orgen/v1.0.0/).

## Architecture Decisions

Significant architectural and technical decisions are recorded in [`docs/adr/`](docs/adr/).

## License

By contributing to this repository, you agree that your contributions will be licensed under the [MIT License](LICENSE). For more context on why this project uses MIT, see [docs/licensing.md](docs/licensing.md).
