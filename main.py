from data.api_stub import fetch_characters_json
from data.image_cache import PortraitCacheManager
from core.service import CharacterParser, CatalogService
from ui.gui_app import CharacterCatalogGUI


def main():
    # 1. Шар даних (DATA): отримуємо JSON та буферизуємо портрети на диск
    raw_json = fetch_characters_json()
    cache_manager = PortraitCacheManager()

    # 2. Шар бізнес-логіки (CORE): парсимо моделі та створюємо сервіс каталогу
    characters = CharacterParser.parse_many(raw_json)
    for char in characters:
        char.portrait_path = cache_manager.get_portrait_path(char.id)

    catalog = CatalogService(characters)

    # 3. Шар представлення (GUI): запускаємо віконний інтерфейс із картками
    app = CharacterCatalogGUI(catalog)
    app.run()


if __name__ == "__main__":
    main()
