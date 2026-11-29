# Факты для записки (проверенные числа проекта)

Источник правды: README.md, docs/work-log.md, data/*.json. Если число меняется на сайте, правь здесь.

- Тема: «Разработка веб-сайта рынка видеоигр Steam». Автор: Клименко Александр Андреевич (GitHub KlimFrckAndrech).
- Сайт: https://klimfrckandrech.github.io/steam-games-market/ ; репозиторий: https://github.com/KlimFrckAndrech/steam-games-market
- 7 страниц: index, catalog, game (по ?id=), prices, platforms, wishlist, about. Статичный сайт без серверной части.
- Набор: Steam Games Dataset 2025 (artermiloff, Kaggle), файл games_march2025_full.csv, срез марта 2025, 94 948 записей, лицензия на Kaggle: MIT.
- Воронка: 94 948 → 94 191 (без дубликатов) → 90 065 (2009–2024) → 28 429 (≥50 отзывов) → 28 350 (без 18+) → 25 835 (без тегов для взрослых) → 25 817 (без не-игр) → 1 536 (стратификация по году и цене, SEED=42).
- Агрегаты по годам и жанрам считаются по всем 25 817 играм (prices.json: byYear, byGenre).
- Решения: доля положительных пересчитывается из positive/negative (Д1); индекс баланса от −100 до +100; игры с ценой 0 бесплатные (Д3); скидка вводится вручную, поле discount не подтверждено (Д2, ограничение v1.0).
- Стек: HTML5, CSS3, JavaScript (ES-модули), Nested БЭМ, Chart.js 4.4.7, Swiper 11.1.14 (CDN jsDelivr с запасными вариантами), localStorage (theme, wishlist ≤10, wishlist-calc), шрифты Rubik и Roboto (woff2 локально).
- Иллюстрации: 10 штук, сгенерированы в Raphael AI (raphael.app) по промптам из docs/illustration-prompts.md, WebP 960 и 480 px.
- Git: 40+ коммитов, 11 Pull Request, ветки feature/*, тег v1.0 (создаёт автор через GitHub Releases).
- Проверки: Playwright на 320/768/1024/1280, обе темы; аудит заголовков, alt, ARIA и контраста без замечаний.
- Скриншоты: docs/screenshots (тёмная и светлая темы, 3 ширины); в текст записки не вставляются, только на GitHub (в приложении В достаточно ссылки).
- Не сравнивать с сегодняшним Steam: набор относится к марту 2025.
