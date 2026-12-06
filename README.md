# my-zootopia-api

[![Commit activity](https://img.shields.io/github/commit-activity/m/davidpowermsit/my-zootopia-api)](https://img.shields.io/github/commit-activity/m/davidpowermsit/my-zootopia-api)
[![License](https://img.shields.io/github/license/davidpowermsit/my-zootopia-api)](https://img.shields.io/github/license/davidpowermsit/my-zootopia-api)

An HTML-based catalogue of animals.

my-zootopia-api fetches animal data (name, diet, locations and type) from the
[API Ninjas Animals API](https://api-ninjas.com/api/animals), turns each animal
into an HTML card, and inserts the cards into
`my_zootopia_api/data/animals_template.html`. The finished page is written to
`my_zootopia_api/data/animals.html`, which you can open in any web browser.

The API requires a free API Ninjas account and API key.

## Requirements

- Python 3.10 or newer (the project pins 3.12.1 in `.python-version`)
- [uv](https://docs.astral.sh/uv/) (recommended) for managing the environment.
  If you don't have it yet, follow the
  [official uv installation guide](https://docs.astral.sh/uv/getting-started/installation/).

The generator itself uses only the Python standard library. The development
tools (pytest, ruff, mypy, pre-commit, tox) are installed by uv.

## Running the project

### With uv (recommended)

```bash
uv run zoo
```

uv creates the virtual environment on first run, then runs the generator.

### With plain Python

From the root of the repository:

```bash
python3 -m my_zootopia_api.animals_web_generator
```

Either way, open `my_zootopia_api/data/animals.html` in your browser to view the
catalogue. This file is generated, so it is ignored by git.

## Development

Install the environment and the pre-commit hooks:

```bash
make install
```

Other useful commands:

```bash
make check   # lock file check, linting (pre-commit) and type checking (mypy)
make test    # run the tests with pytest
make help    # list all available make targets
```

---

Repository initiated with [osprey-oss/cookiecutter-uv](https://github.com/osprey-oss/cookiecutter-uv).
