# Contributing

Thank you for considering contributing to this repository! Below are the conventions used to keep the codebase and git history clean and consistent.

## Adding a script

Use the same `snake_case` name for the script and its Markdown documentation. Give the script a dedicated test file with that same name prefixed by `test_`.

For example, adding `csv_to_markdown.py` would give this layout:

```text
python-scripts/
├── csv_to_markdown.py
├── tests/
│   └── test_csv_to_markdown.py
└── docs/
    ├── scripts/
    │   └── csv_to_markdown.md
    ├── adr/
    │   └── 0001-organize-repository-content.md
    └── licensing.md
```

In the script’s Markdown file, describe what it does and show how to run it. Add a short entry under Tools in the [README](README.md) and link it to that file.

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

Record a technical or structural choice in an architecture decision record (ADR) when the reasoning or trade-offs will matter to someone revisiting it. An ADR can cover the repository or an individual script. Keep routine script-specific rationale in the script's own documentation. See [`docs/adr/`](docs/adr/) for the existing records.

## License

By contributing to this repository, you agree that your contributions will be licensed under the [MIT License](LICENSE). For more context on why this project uses MIT, see [docs/licensing.md](docs/licensing.md).
