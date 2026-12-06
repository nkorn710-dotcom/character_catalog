import tkinter as tk
from tkinter import ttk
from typing import List
from core.models import Character
from core.service import CatalogService


class CharacterCatalogGUI:
    """
    Графічний інтерфейс користувача (GUI) для каталогу персонажів.
    Реалізує прокручуваний список композитних карток персонажів
    із використанням бібліотеки tkinter (Event-driven модель).
    """

    def __init__(self, catalog_service: CatalogService):
        self.catalog = catalog_service
        self.image_refs = []  # Зберігаємо посилання на картинки, щоб збирач сміття їх не видалив

        # 1. Створення головного вікна програми
        self.root = tk.Tk()
        self.root.title("Genshin Impact — Каталог персонажів")
        self.root.geometry("620x540")
        self.root.configure(bg="#1e1e2e")

        self._build_header()
        self._build_scrollable_area()

        # Відображаємо всіх персонажів при старті
        self.render_cards(self.catalog.get_all())

    def _build_header(self) -> None:
        """Верхня панель із заголовком та кнопками фільтрації."""
        header_frame = tk.Frame(self.root, bg="#181825", pady=12, padx=15)
        header_frame.pack(fill="x")

        title_label = tk.Label(
            header_frame,
            text="Каталог персонажів",
            font=("Segoe UI", 16, "bold"),
            fg="#cdd6f4",
            bg="#181825"
        )
        title_label.pack(anchor="w")

        # Панель кнопок фільтрації (Event-driven підписка на кліки)
        btn_frame = tk.Frame(header_frame, bg="#181825", pady=8)
        btn_frame.pack(fill="x")

        filters = [
            ("Усі", lambda: self.render_cards(self.catalog.get_all())),
            ("Pyro 🔥", lambda: self.render_cards(self.catalog.filter_by_vision("Pyro"))),
            ("Hydro 💧", lambda: self.render_cards(self.catalog.filter_by_vision("Hydro"))),
            ("5 Зірок ★", lambda: self.render_cards(self.catalog.filter_by_rarity(5))),
        ]

        for text, command in filters:
            btn = tk.Button(
                btn_frame,
                text=text,
                command=command,
                font=("Segoe UI", 10, "bold"),
                bg="#313244",
                fg="#cdd6f4",
                activebackground="#45475a",
                activeforeground="#ffffff",
                relief="flat",
                padx=12,
                pady=4,
                cursor="hand2"
            )
            btn.pack(side="left", padx=(0, 8))

    def _build_scrollable_area(self) -> None:
        """Створює контейнер із вертикальною прокруткою для карток персонажів."""
        container = tk.Frame(self.root, bg="#1e1e2e")
        container.pack(fill="both", expand=True, padx=15, pady=10)

        self.canvas = tk.Canvas(container, bg="#1e1e2e", highlightthickness=0)
        scrollbar = ttk.Scrollbar(container, orient="vertical", command=self.canvas.yview)

        self.cards_frame = tk.Frame(self.canvas, bg="#1e1e2e")
        self.cards_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.cards_frame, anchor="nw", width=570)
        self.canvas.configure(yscrollcommand=scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Підтримка прокрутки коліщатком миші
        self.canvas.bind_all(
            "<MouseWheel>",
            lambda e: self.canvas.yview_scroll(int(-1 * (e.delta / 120)), "units")
        )

    def render_cards(self, characters: List[Character]) -> None:
        """Очищає список та відмальовує композитні картки для переданих персонажів."""
        for widget in self.cards_frame.winfo_children():
            widget.destroy()
        self.image_refs.clear()

        for char in characters:
            self._create_character_card(char)

    def _create_character_card(self, char: Character) -> None:
        """Створює одну композитну картку персонажа (Портрет + Ім'я + Деталі)."""
        card = tk.Frame(
            self.cards_frame,
            bg="#2a2b3d",
            bd=1,
            relief="solid",
            padx=12,
            pady=12
        )
        card.pack(fill="x", pady=6)

        # Ліва частина картки: Портрет персонажа з локального кешу
        if char.portrait_path:
            try:
                img = tk.PhotoImage(file=char.portrait_path)
                self.image_refs.append(img)
                img_label = tk.Label(card, image=img, bg="#2a2b3d")
                img_label.pack(side="left", padx=(0, 14))
            except Exception:
                pass

        # Права частина картки: Текстова інформація
        info_frame = tk.Frame(card, bg="#2a2b3d")
        info_frame.pack(side="left", fill="both", expand=True)

        name_label = tk.Label(
            info_frame,
            text=f"{char.name}  {char.rarity_stars}",
            font=("Segoe UI", 13, "bold"),
            fg="#f9e2af",
            bg="#2a2b3d"
        )
        name_label.pack(anchor="w")

        title_label = tk.Label(
            info_frame,
            text=f"«{char.title}»",
            font=("Segoe UI", 9, "italic"),
            fg="#a6adc8",
            bg="#2a2b3d"
        )
        title_label.pack(anchor="w", pady=(0, 4))

        details_label = tk.Label(
            info_frame,
            text=f"Стихія: {char.vision}  |  Зброя: {char.weapon}  |  Регіон: {char.nation}",
            font=("Segoe UI", 10, "bold"),
            fg="#89b4fa",
            bg="#2a2b3d"
        )
        details_label.pack(anchor="w")

        skills_label = tk.Label(
            info_frame,
            text=f"Навички: {', '.join(char.skills_names)}",
            font=("Segoe UI", 9),
            fg="#cdd6f4",
            bg="#2a2b3d",
            wraplength=450,
            justify="left"
        )
        skills_label.pack(anchor="w", pady=(4, 0))

    def run(self) -> None:
        """Запускає головний цикл обробки подій вікна."""
        self.root.mainloop()
