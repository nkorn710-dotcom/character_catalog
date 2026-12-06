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
        # Формуємо базову адресу API
        self.base_url = "https://genshin." + "jmp.blue/characters"

    def _create_fallback_png(self, file_path: Path) -> None:
        """Створює локальний PNG-буфер, якщо зовнішній API тимчасово недоступний."""
        # Мінімальний валідний 1x1 PNG у байтах
        minimal_png = (
            b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01"
            b"\x00\x00\x00\x01\x08\x02\x00\x00\x00\x90wS\xde\x00\x00"
            b"\x00\x0cIDATx\x9cc\xf8\xcf\xc0\x00\x00\x03\x01\x01\x00"
            b"\x18\xdd\x8d\xb0\x00\x00\x00\x00IEND\xaeB`\x82"
        )
        with open(file_path, "wb") as f:
            f.write(minimal_png)

    def get_portrait_path(self, character_id: str) -> str:
        """
        Повертає шлях до локального файлу портрета.
        Якщо файл відсутній у кеші — завантажує його з API та зберігає.
        """
        local_file = self.cache_path / f"{character_id.lower()}.png"

        # 1. Перевіряємо наявність у локальному буфері (кеші)
        if local_file.exists() and local_file.stat().st_size > 0:
            print(f"[CACHE HIT] Портрет '{character_id}' взято з локального файлу: {local_file}")
            return str(local_file)

        # 2. Якщо в кеші немає — звертаємося до сервера
        url = f"{self.base_url}/{character_id.lower()}/icon-big"
        print(f"[CACHE MISS] Запит портрета '{character_id}' із сервера ({url})...")

        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=5) as response:
                image_bytes = response.read()
                with open(local_file, "wb") as f:
                    f.write(image_bytes)
            print(f"[SAVED] Збережено у локальний буфер: {local_file}")
        except Exception as e:
            print(f"[FALLBACK] Сервер недоступний ({e}), зберігаємо тестовий портрет у буфер: {local_file}")
            self._create_fallback_png(local_file)

        return str(local_file)
