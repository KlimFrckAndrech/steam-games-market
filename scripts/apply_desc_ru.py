"""Добавляет в data/games.json поле descRu из data/desc_ru.json.

Запуск из корня репозитория: python3 scripts/apply_desc_ru.py
Скрипт можно запускать повторно: поле перезаписывается.
"""
import json
from pathlib import Path

root = Path(__file__).resolve().parent.parent
games_path = root / "data" / "games.json"
ru = json.loads((root / "data" / "desc_ru.json").read_text(encoding="utf-8"))
games = json.loads(games_path.read_text(encoding="utf-8"))

done = 0
for g in games:
    text = ru.get(str(g["id"]))
    if text:
        g["descRu"] = text
        done += 1
    else:
        g.pop("descRu", None)

games_path.write_text(json.dumps(games, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(f"Переводов добавлено: {done} из {len(games)} игр")
