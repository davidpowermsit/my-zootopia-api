# my-zootopia-api

[![Commit activity](https://img.shields.io/github/commit-activity/m/davidpowermsit/my-zootopia-api)](https://img.shields.io/github/commit-activity/m/davidpowermsit/my-zootopia-api)
[![License](https://img.shields.io/github/license/davidpowermsit/my-zootopia-api)](https://img.shields.io/github/license/davidpowermsit/my-zootopia-api)

An HTML-based catalogue of animals.

Type in the name of an animal and my-zootopia-api builds a web page of
information cards for every matching animal. It's a small, beginner-friendly
project for anyone who wants to see how to call a REST API from Python and turn
the results into HTML.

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

The project depends on [httpx](https://www.python-httpx.org/) (HTTP requests)
and [python-dotenv](https://pypi.org/project/python-dotenv/) (loading settings
from `.env`). The development tools (pytest, ruff, mypy, pre-commit, tox) are
installed by uv.

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/davidpowermsit/my-zootopia-api.git
   cd my-zootopia-api
   ```

2. Install the dependencies:

   ```bash
   uv sync
   ```

3. Create a `.env` file in the root of the repository with your API key and
   the API's base URL:

   ```dotenv
   API_KEY=your-api-ninjas-key
   BASE_URL=https://api.api-ninjas.com
   ```

   You can get a key by signing up at [api-ninjas.com](https://api-ninjas.com/).
   `.env` is ignored by git, so your key stays private.

## Running the project

### With uv (recommended)

```bash
uv run zoo
```

uv creates the virtual environment on first run, then runs the generator.

### With plain Python

From the root of the repository, with the virtual environment activated:

```bash
python3 -m my_zootopia_api.animals_web_generator
```

The program asks you for the name of an animal:

```text
Enter a name of an animal: fox
Website was successfully generated to the file animals.html.
```

If no animal matches, the page shows a message saying so instead.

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

## Contributing

Contributions are welcome! To suggest a change:

1. Fork the repository and create a branch for your change.
2. Run `make install` so the pre-commit hooks check your code on every commit.
3. Make your change, then run `make check` and `make test` and make sure both pass.
4. Open a pull request describing what you changed and why.

For bugs or ideas, please open an issue first.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

Repository initiated with [osprey-oss/cookiecutter-uv](https://github.com/osprey-oss/cookiecutter-uv).
