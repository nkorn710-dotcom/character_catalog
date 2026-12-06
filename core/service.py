import json
from typing import List, Optional
from core.models import Character


class CharacterParser:
    """Відповідає за перетворення сирого JSON з API у бізнес-моделі Character."""

    @staticmethod
    def parse_single(raw_item: dict) -> Character:
        # Витягуємо лише назви навичок із вкладеного списку skillTalents
        talents = raw_item.get("skillTalents", [])
        skills_names = [t.get("name", "Unknown Skill") for t in talents]

        return Character(
            id=raw_item.get("id", "unknown"),
            name=raw_item.get("name", "Unknown"),
            title=raw_item.get("title", "No Title"),
            vision=raw_item.get("vision", "None"),
            weapon=raw_item.get("weapon", "Unknown"),
            rarity=int(raw_item.get("rarity", 4)),
            nation=raw_item.get("nation", "Unknown"),
            description=raw_item.get("description", ""),
            skills_names=skills_names
        )

    @classmethod
    def parse_many(cls, json_string: str) -> List[Character]:
        raw_list = json.loads(json_string)
        return [cls.parse_single(item) for item in raw_list]


class CatalogService:
    """
    Ядро бізнес-логіки каталогу.
    Готує та фільтрує дані для компонента графічного інтерфейсу (ViewModel).
    """

    def __init__(self, characters: List[Character]):
        self._characters = characters

    def get_all(self) -> List[Character]:
        return self._characters

    def filter_by_vision(self, vision: str) -> List[Character]:
        return [c for c in self._characters if c.vision.lower() == vision.lower()]

    def filter_by_rarity(self, rarity: int) -> List[Character]:
        return [c for c in self._characters if c.rarity == rarity]

    def find_by_name(self, name: str) -> Optional[Character]:
        for c in self._characters:
            if c.name.lower() == name.lower():
                return c
        return None
