import json
from pathlib import Path

CUSTOM_CHARS_FILE = Path("custom_characters.json")


def fetch_characters_json() -> str:
    """
    Повертає сирий JSON-рядок: базові персонажі з API + створені користувачем персонажі.
    """
    raw_api_data = [
        {
            "id": "diluc",
            "name": "Diluc",
            "title": "The Dark Side of Dawn",
            "vision": "Pyro",
            "weapon": "Claymore",
            "nation": "Mondstadt",
            "rarity": 5,
            "description": "The tycoon of a winery empire in Mondstadt, unmatched in every possible way.",
            "skillTalents": [
                {"name": "Tempered Sword"},
                {"name": "Searing Onslaught"},
                {"name": "Dawn"}
            ]
        },
        {
            "id": "furina",
            "name": "Furina",
            "title": "Endless Solo of Solitude",
            "vision": "Hydro",
            "weapon": "Sword",
            "nation": "Fontaine",
            "rarity": 5,
            "description": "The absolute focus of the stage of judgment, until the final applause sounds.",
            "skillTalents": [
                {"name": "Soloist's Solicitation"},
                {"name": "Salon Solitaire"},
                {"name": "Let the People Rejoice"}
            ]
        },
        {
            "id": "bennett",
            "name": "Bennett",
            "title": "Trial by Fire",
            "vision": "Pyro",
            "weapon": "Sword",
            "nation": "Mondstadt",
            "rarity": 4,
            "description": "A good-natured adventurer from Mondstadt who's unfortunately extremely unlucky.",
            "skillTalents": [
                {"name": "Strike of Fortune"},
                {"name": "Passion Overload"},
                {"name": "Fantastic Voyage"}
            ]
        }
    ]

    # Додаємо збережених користувачем персонажів, якщо файл існує
    if CUSTOM_CHARS_FILE.exists():
        try:
            with open(CUSTOM_CHARS_FILE, "r", encoding="utf-8") as f:
                custom_list = json.load(f)
                raw_api_data.extend(custom_list)
        except Exception:
            pass

    return json.dumps(raw_api_data, ensure_ascii=False)


def save_custom_character(character_dict: dict) -> None:
    """Зберігає нового персонажа, створеного користувачем, у локальний JSON-файл."""
    existing = []
    if CUSTOM_CHARS_FILE.exists():
        try:
            with open(CUSTOM_CHARS_FILE, "r", encoding="utf-8") as f:
                existing = json.load(f)
        except Exception:
            existing = []

    existing.append(character_dict)
    with open(CUSTOM_CHARS_FILE, "w", encoding="utf-8") as f:
        json.dump(existing, f, ensure_ascii=False, indent=2)
