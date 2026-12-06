from typing import List
from core.models import Character


class ConsoleView:
    """Заглушка графічного інтерфейсу (GUI) для перевірки роботи бізнес-логіки та кешу."""

    @staticmethod
    def show_characters(title: str, characters: List[Character]) -> None:
        print(f"\n=== {title} ({len(characters)}) ===")
        for char in characters:
            print(f"• {char.short_info} | Регіон: {char.nation}")
            print(f"  Титул: {char.title}")
            print(f"  Навички: {', '.join(char.skills_names)}")
            print(f"  Локальний портрет: {char.portrait_path or 'Не завантажено'}")
