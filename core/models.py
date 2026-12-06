from dataclasses import dataclass
from typing import List


@dataclass
class Character:
    """Бізнес-модель персонажа, підготовлена для відображення в інтерфейсі."""
    id: str
    name: str
    title: str
    vision: str          # Стихія (Pyro, Hydro, Anemo тощо)
    weapon: str          # Тип зброї (Sword, Bow тощо)
    rarity: int          # Кількість зірок (4 або 5)
    nation: str          # Регіон (Mondstadt, Liyue тощо)
    description: str
    skills_names: List[str]
    portrait_path: str = ""  # Локальний шлях до закешованого портрета

    @property
    def rarity_stars(self) -> str:
        """Повертає рідкість у вигляді зірочок для зручного виводу в UI."""
        return "★" * self.rarity

    @property
    def short_info(self) -> str:
        """Форматований короткий опис для картки персонажа."""
        return f"{self.name} ({self.rarity_stars}) — {self.vision} | {self.weapon}"
