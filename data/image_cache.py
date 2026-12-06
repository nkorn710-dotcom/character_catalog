import struct
import zlib
import urllib.request
from pathlib import Path


class PortraitCacheManager:
    """
    Менеджер буферизації (кешування) портретів персонажів.
    Зберігає завантажені зображення у локальну файлову систему,
    щоб уникнути повторних запитів до сервера.
    """

    def __init__(self, cache_dir: str = ".cache/portraits"):
        self.cache_path = Path(cache_dir)
        self.cache_path.mkdir(parents=True, exist_ok=True)
        self.base_url = "https://genshin." + "jmp.blue/characters"

    def _create_fallback_png(self, file_path: Path, character_id: str) -> None:
        """Генерує валідний 64x64 кольоровий PNG-портрет у байтах, якщо API недоступний."""
        colors = {
            "diluc": (220, 70, 50),    # Pyro червоно-помаранчевий
            "furina": (50, 140, 230),  # Hydro синій
            "bennett": (235, 110, 45), # Pyro вогняний
        }
        r, g, b = colors.get(character_id.lower(), (130, 100, 200))
        width, height = 64, 64

        raw_rows = []
        for y in range(height):
            row = bytearray([0])  # Фільтр рядка PNG
            for x in range(width):
                # Малюємо рамку та градієнт усередині портрета
                if x < 3 or x >= width - 3 or y < 3 or y >= height - 3:
                    row.extend([255, 215, 0])  # Золота рамка
                else:
                    factor = 0.7 + 0.3 * (y / height)
                    row.extend([int(r * factor), int(g * factor), int(b * factor)])
            raw_rows.append(bytes(row))

        raw_data = b"".join(raw_rows)

        def png_chunk(chunk_type: bytes, data: bytes) -> bytes:
            chunk = chunk_type + data
            return struct.pack("!I", len(data)) + chunk + struct.pack("!I", zlib.crc32(chunk) & 0xFFFFFFFF)

        ihdr = struct.pack("!IIBBBBB", width, height, 8, 2, 0, 0, 0)
        png_bytes = (
            b"\x89PNG\r\n\x1a\n"
            + png_chunk(b"IHDR", ihdr)
            + png_chunk(b"IDAT", zlib.compress(raw_data))
            + png_chunk(b"IEND", b"")
        )
        with open(file_path, "wb") as f:
            f.write(png_bytes)

    def get_portrait_path(self, character_id: str) -> str:
        """
        Повертає шлях до локального файлу портрета.
        Якщо файл відсутній у кеші — завантажує його з API та зберігає.
        """
        local_file = self.cache_path / f"{character_id.lower()}.png"

        # Перевіряємо, чи є вже повноцінний кешований файл (> 100 байт)
        if local_file.exists() and local_file.stat().st_size > 100:
            return str(local_file)

        url = f"{self.base_url}/{character_id.lower()}/icon-big"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=5) as response:
                image_bytes = response.read()
                with open(local_file, "wb") as f:
                    f.write(image_bytes)
        except Exception:
            self._create_fallback_png(local_file, character_id)

        return str(local_file)
