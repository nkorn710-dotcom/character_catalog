import sys
from data.api_stub import fetch_characters_json
from data.image_cache import PortraitCacheManager
from core.service import CharacterParser, CatalogService
from ui.gui_app import CharacterCatalogGUI
from ui.console_view import ConsoleView


def launch_gui() -> None:
    raw_json = fetch_characters_json()
    cache_manager = PortraitCacheManager()

    characters = CharacterParser.parse_many(raw_json)
    for char in characters:
        char.portrait_path = cache_manager.get_portrait_path(char.id)

    catalog = CatalogService(characters)
    app = CharacterCatalogGUI(catalog)
    app.run()


def main() -> None:
    # Якщо передано аргумент --cli, запускаємо командний інтерфейс
    if "--cli" in sys.argv:
        ConsoleView.run_cli()
    else:
        launch_gui()


if __name__ == "__main__":
    main()
