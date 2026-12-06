from typing import List
from core.models import Character
from core.service import CharacterParser, CatalogService
from data.api_stub import fetch_characters_json, save_custom_character
from data.image_cache import PortraitCacheManager


class ConsoleView:
    """Командний інтерфейс (CLI) каталогу персонажів."""

    @staticmethod
    def show_characters(title: str, characters: List[Character]) -> None:
        print(f"\n=== {title} ({len(characters)}) ===")
        for char in characters:
            api_img_url = f"https://jmp.blue{char.id}/icon-big"
            print(f"• {char.short_info} | Регіон: {char.nation}")
            print(f"  Титул: {char.title}")
            print(f"  Навички: {', '.join(char.skills_names)}")
            print(f"  Графіка (API): {api_img_url}")
            print(f"  Локальний кеш: {char.portrait_path or 'Не завантажено'}")

    @classmethod
    def create_character_dialog(cls) -> dict:
        """Інтерактивний діалог створення нового персонажа."""
        print("\n--- Створення нового персонажа ---")
        name = input("Введіть ім'я персонажа (наприклад, Kaeya): ").strip() or "Custom Hero"
        char_id = name.lower().replace(" ", "-")
        title = input("Введіть титул: ").strip() or "Wanderer"
        vision = input("Введіть стихію (Pyro / Hydro / Cryo / Electro / Anemo / Geo / Dendro): ").strip() or "Anemo"
        weapon = input("Введіть тип зброї (Sword / Claymore / Bow / Polearm / Catalyst): ").strip() or "Sword"
        rarity_str = input("Введіть рідкість (4 або 5): ").strip()
        rarity = int(rarity_str) if rarity_str in ("4", "5") else 4
        nation = input("Введіть регіон (Mondstadt / Liyue / Inazuma / Sumeru / Fontaine): ").strip() or "Mondstadt"
        skills_raw = input("Введіть назви навичок через кому: ").strip()
        skills = [{"name": s.strip()} for s in skills_raw.split(",") if s.strip()] or [{"name": "Basic Attack"}]

        return {
            "id": char_id,
            "name": name,
            "title": title,
            "vision": vision,
            "weapon": weapon,
            "nation": nation,
            "rarity": rarity,
            "description": f"Custom character {name}",
            "skillTalents": skills
        }

    @classmethod
    def run_cli(cls) -> None:
        """Запускає інтерактивне меню командного інтерфейсу."""
        cache_manager = PortraitCacheManager()

        while True:
            print("\n==============================")
            print("  КАТАЛОГ ПЕРСОНАЖІВ (CLI)")
            print("==============================")
            print("1. Оновити та вивести список усіх персонажів")
            print("2. Створити нового персонажа та зберегти")
            print("0. Вихід")

            choice = input("Оберіть дію (0-2): ").strip()

            if choice == "1":
                raw_json = fetch_characters_json()
                characters = CharacterParser.parse_many(raw_json)
                for c in characters:
                    c.portrait_path = cache_manager.get_portrait_path(c.id)
                catalog = CatalogService(characters)
                cls.show_characters("Усі доступні персонажі", catalog.get_all())

            elif choice == "2":
                new_char_data = cls.create_character_dialog()
                save_custom_character(new_char_data)
                print(f"[OK] Персонажа '{new_char_data['name']}' успішно збережено у файл custom_characters.json!")

            elif choice == "0":
                print("Завершення роботи CLI.")
                break
            else:
                print("Невірний вибір. Спробуйте ще раз.")
