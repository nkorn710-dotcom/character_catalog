import json


def fetch_characters_json() -> str:
    """
    Заглушка інфраструктурного шару (Постійність / API).
    Повертає сирий JSON-рядок у форматі реального API https://jmp.blue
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
    return json.dumps(raw_api_data, ensure_ascii=False)
