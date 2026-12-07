# python-scripts

A collection of small, standalone Python scripts.

## Tools

Each tool is a standalone command-line script that declares its own dependencies using [PEP 723](https://peps.python.org/pep-0723/) inline script metadata.

* [hello](docs/scripts/hello.md) prints a greeting for an optional name.

## Installation

The tools do not need to be installed. Install [uv](https://docs.astral.sh/uv/) to run them:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## Usage

```bash
uv run <script_name>.py --help
```

## Documentation

* **Architecture Decision Records:** [`docs/adr/`](docs/adr/)
* **Licensing Rationale:** [`docs/licensing.md`](docs/licensing.md)

## Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for commit message guidelines and repository conventions.

## License

This project is licensed under the [MIT License](LICENSE). See [Licensing](docs/licensing.md) for the rationale behind this choice.
