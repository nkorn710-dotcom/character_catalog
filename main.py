from data.api_stub import fetch_characters_json
from core.service import CharacterParser, CatalogService
from ui.console_view import ConsoleView


def main():
    # 1. Отримуємо сирі JSON-дані з шару даних (заглушка API)
    raw_json = fetch_characters_json()

    # 2. Передаємо JSON у бізнес-логіку для парсингу в моделі
    characters = CharacterParser.parse_many(raw_json)
    catalog = CatalogService(characters)

    # 3. Передаємо готові дані у представлення (імітація GUI)
    ConsoleView.show_characters("Усі персонажі", catalog.get_all())
    ConsoleView.show_characters("Персонажі стихії Pyro", catalog.filter_by_vision("Pyro"))
    ConsoleView.show_characters("5-зіркові персонажі", catalog.filter_by_rarity(5))


if __name__ == "__main__":
    main()
