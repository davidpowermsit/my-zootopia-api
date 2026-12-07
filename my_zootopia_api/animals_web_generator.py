from pathlib import Path

from my_zootopia_api import data_fetcher

DATA_DIR = Path(__file__).parent / "data"
HTML_TEMP_FILE = DATA_DIR / "animals_template.html"
HTML_FILE = DATA_DIR / "animals.html"
PLACEHOLDER = "__REPLACE_ANIMALS_INFO__"


def animal_info_list(animal_data: list[dict]) -> str:
    """Return the HTML cards for all animals as one string."""
    cards = "".join(serialize_animal(animal) for animal in animal_data)
    return cards


def not_found_message(name: str) -> str:
    """Return an HTML message saying no animal called 'name' was found."""
    return f'<h2>The animal "{name}" doesn\'t exist.</h2>'


def serialize_animal(animal: dict) -> str:
    """Return an HTML <li> card for a single animal."""
    characteristics = animal.get("characteristics", {})
    name = animal.get("name", "")
    diet = characteristics.get("diet", "")
    locations = ", ".join(animal.get("locations", []))
    animal_type = characteristics.get("type", "")

    card = '<li class="cards__item">\n'
    card += f'  <div class="card__title">{name}</div>\n'
    card += '  <ul class="card__text">\n'
    card += f"    <li><strong>Diet:</strong> {diet}</li>\n"
    card += f"    <li><strong>Location:</strong> {locations}</li>\n"
    if animal_type:
        card += f"    <li><strong>Type:</strong> {animal_type}</li>\n"
    card += "  </ul>\n"
    card += "</li>\n"
    return card


def load_template() -> str:
    """Return the HTML template's contents, or an empty string on error."""
    try:
        with open(HTML_TEMP_FILE) as fileobj:
            return fileobj.read()
    except OSError:
        print("animals_template.html not found")
        return ""


def write_html(content: str) -> None:
    """Write the finished HTML to animals.html."""
    try:
        with open(HTML_FILE, "w") as fileobj:
            fileobj.write(content)
    except OSError as err:
        print(f"Could not write animals.html: {err}")


def main() -> None:
    """Build animals.html by filling the template with animal cards."""
    template = load_template()
    if not template:
        return

    animal_name = input("Enter a name of an animal: ").strip()
    animal_data = data_fetcher.fetch_data(animal_name)  # terrible name :P
    if animal_data:
        content = f'<ul class="cards">\n{animal_info_list(animal_data)}</ul>'
    else:
        content = not_found_message(animal_name)
    write_html(template.replace(PLACEHOLDER, content))
    print("Website was successfully generated to the file animals.html.")


if __name__ == "__main__":
    main()
