from data.api_stub import fetch_characters_json
from data.image_cache import PortraitCacheManager
from core.service import CharacterParser, CatalogService
from ui.console_view import ConsoleView


def main():
    # 1. Отримуємо сирі JSON-дані з шару даних
    raw_json = fetch_characters_json()

    # 2. Перетворюємо JSON у бізнес-моделі
    characters = CharacterParser.parse_many(raw_json)

    # 3. Завантажуємо та буферизуємо портрети персонажів у локальні файли
    cache_manager = PortraitCacheManager()
    print("--- Перевірка завантаження та буферизації портретів ---")
    for char in characters:
        char.portrait_path = cache_manager.get_portrait_path(char.id)

    # 4. Передаємо підготовлені дані в сервіс та виводимо результат
    catalog = CatalogService(characters)
    ConsoleView.show_characters("Усі персонажі з локальними портретами", catalog.get_all())


if __name__ == "__main__":
    main()
