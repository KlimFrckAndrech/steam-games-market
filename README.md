# Steam Games Market — аналитический сайт о рынке видеоигр

Курсовая работа «Разработка веб-сайта рынка видеоигр Steam».
Статический многостраничный сайт без серверной части (HTML5, CSS3, JavaScript) о закономерностях
**выборки** из набора данных «Steam Games Dataset 2025». Сайт не предсказывает успех игры и не
рекомендует цену. Покупки на сайте нет, цены только информационные.

Автор: Клименко Александр Андреевич.

## Ссылки

- Сайт (GitHub Pages): https://klimfrckandrech.github.io/steam-games-market/
- Репозиторий: https://github.com/KlimFrckAndrech/steam-games-market
- Набор данных (Kaggle): https://www.kaggle.com/datasets/artermiloff/steam-games-dataset
  — «Steam Games Dataset 2025», автор artermiloff, лицензия MIT (по данным страницы набора).
  Использован файл `games_march2025_full.csv`, снимок на март 2025 года (94 948 записей, 47 столбцов).
  Дата скачивания: ноябрь 2026.
- Ноутбук подготовки данных (Google Colab): https://colab.research.google.com/github/KlimFrckAndrech/steam-games-market/blob/main/notebooks/steam_data_prep.ipynb

## Что умеет сайт

| Страница | Назначение |
|----------|------------|
| `index.html` | Главная: слайдер «Лучшие по отзывам» (Swiper), «Новинки», вопросы и ответы о выборке |
| `catalog.html` | Каталог: поиск, фильтры по цене, жанру, платформе, русскому языку и году, сортировка, пагинация, быстрый просмотр |
| `game.html?id=` | Карточка игры по параметру адреса: цена, платформы, шкала отзывов, скриншоты, похожие игры |
| `prices.html` | Цена и отзывы, число игр по годам и жанрам (графики Chart.js) |
| `platforms.html` | Платформы и доля игр с русским языком (графики Chart.js) |
| `wishlist.html` | Список желаемого (до 10 игр, localStorage) и калькулятор: цена со скидкой, итог, стоимость часа |
| `about.html` | Источник и версия набора, схема полей, ограничения, глоссарий, лицензии, Schema.org Dataset |

Переключатель светлой и тёмной темы сохраняется в `localStorage`. Четыре модальных окна: быстрый просмотр
игры, «Как считается доля положительных отзывов», «Ограничения данных», «Условия использования обложек»
(плюс итог списка желаемого и увеличенный скриншот).

## Скриншоты

В `docs/screenshots/` лежат снимки страниц в тёмной (`black_*`) и светлой (`white_*`) темах при ширине 1280, 768 и 320 px. Ниже версии 1280×800; остальные размеры открываются по ссылкам. Карточка игры (`game.html`) зависит от параметра адреса, поэтому в набор не вошла.

| Страница | Тёмная тема | Светлая тема | Другие размеры |
|---|---|---|---|
| Главная | <img src="docs/screenshots/black_general_1280_800.jpg" width="300" alt="Главная, тёмная тема"> | <img src="docs/screenshots/white_general_1280_800.jpg" width="300" alt="Главная, светлая тема"> | [768 тёмная](docs/screenshots/black_general_768_1024.jpg), [768 светлая](docs/screenshots/white_general_768_1024.jpg), [320 тёмная](docs/screenshots/black_general_320_1024.jpg), [320 светлая](docs/screenshots/white_general_320_1024.jpg) |
| Каталог | <img src="docs/screenshots/black_catalog_1280_800.jpg" width="300" alt="Каталог, тёмная тема"> | <img src="docs/screenshots/white_catalog_1280_800.jpg" width="300" alt="Каталог, светлая тема"> | [768 тёмная](docs/screenshots/black_catalog_768_1024.jpg), [768 светлая](docs/screenshots/white_catalog_768_1024.jpg), [320 тёмная](docs/screenshots/black_catalog_320_1024.jpg), [320 светлая](docs/screenshots/white_catalog_320_1024.jpg) |
| Цены | <img src="docs/screenshots/black_prices_1280_800.jpg" width="300" alt="Цены, тёмная тема"> | <img src="docs/screenshots/white_prices_1280_800.jpg" width="300" alt="Цены, светлая тема"> | [768 тёмная](docs/screenshots/black_prices_768_1024.jpg), [768 светлая](docs/screenshots/white_prices_768_1024.jpg), [320 тёмная](docs/screenshots/black_prices_320_1024.jpg), [320 светлая](docs/screenshots/white_prices_320_1024.jpg) |
| Платформы | <img src="docs/screenshots/black_platforms_1280_800.jpg" width="300" alt="Платформы, тёмная тема"> | <img src="docs/screenshots/white_platforms_1280_800.jpg" width="300" alt="Платформы, светлая тема"> | [768 тёмная](docs/screenshots/black_platforms_768_1024.jpg), [768 светлая](docs/screenshots/white_platforms_768_1024.jpg), [320 тёмная](docs/screenshots/black_platforms_320_1024.jpg), [320 светлая](docs/screenshots/white_platforms_320_1024.jpg) |
| Список желаемого | <img src="docs/screenshots/black_wishlist_1280_800.jpg" width="300" alt="Список желаемого, тёмная тема"> | <img src="docs/screenshots/white_wishlist_1280_800.jpg" width="300" alt="Список желаемого, светлая тема"> | [768 тёмная](docs/screenshots/black_wishlist_768_1024.jpg), [768 светлая](docs/screenshots/white_wishlist_768_1024.jpg), [320 тёмная](docs/screenshots/black_wishlist_320_1024.jpg), [320 светлая](docs/screenshots/white_wishlist_320_1024.jpg) |
| О данных | <img src="docs/screenshots/black_about_1280_800.jpg" width="300" alt="О данных, тёмная тема"> | <img src="docs/screenshots/white_about_1280_800.jpg" width="300" alt="О данных, светлая тема"> | [768 тёмная](docs/screenshots/black_about_768_1024.jpg), [768 светлая](docs/screenshots/white_about_768_1024.jpg), [320 тёмная](docs/screenshots/black_about_320_1024.jpg), [320 светлая](docs/screenshots/white_about_320_1024.jpg) |

## Стек

| Что | Версия |
|-----|--------|
| HTML5, CSS3 (Grid, Flexbox, CSS-переменные, Nested БЭМ) | — |
| JavaScript (ES-модули, fetch, localStorage), без фреймворков | — |
| Chart.js | 4.4.7 (CDN jsDelivr) |
| Swiper | 11.1.14 (CDN jsDelivr) |
| Шрифты Rubik (заголовки) и Roboto (текст) | локально, `fonts/` |
| Python 3 + pandas, Google Colab | подготовка данных |

## Структура репозитория

```
steam-games-market/
├── index.html  catalog.html  game.html  prices.html
├── platforms.html  wishlist.html  about.html
├── css/        style.css (только @import), variables.css, base.css, fonts.css
├── blocks/     Nested БЭМ: блок/ → блок.css, elements/, modifiers/
├── js/         main.js и модули: data, format, wishlist, game-card, catalog, charts ...
├── data/       games.json, prices.json, platforms.json
├── images/     WebP-иллюстрации, заглушка обложки, favicon
├── fonts/      woff2 Rubik и Roboto
├── notebooks/  копия ноутбука Colab
├── docs/       журнал работы, вопросы руководителю, промпты иллюстраций, скриншоты
├── README.md  LICENSE  .gitignore
```

## Подготовка данных

Скрипт: `notebooks/steam_data_prep.ipynb` (запускается в Google Colab, набор скачивается через `kagglehub`).
Результат сохраняется в `data/`. Воронка отбора:

| Шаг | Записей осталось |
|-----|------------------|
| Исходные записи | 94 948 |
| Без дубликатов по названию | 94 191 |
| Год выхода 2009–2024 (2025 в наборе неполный) | 90 065 |
| Не менее 50 отзывов (`num_reviews_total`) | 28 429 |
| Без возрастного ограничения 18+ | 28 350 |
| Без тегов для взрослых (Hentai, Nudity, Sexual Content, NSFW, Mature) | 25 835 |
| Без программ, не являющихся играми | 25 817 |
| Итоговая выборка (стратификация по году и цене, seed 42) | 1 497 |

Принятые решения:

- **Отзывы:** доля положительных пересчитывается по `positive` и `negative`; для игр без этих
  чисел берётся готовая `pct_pos_total` (поле `pctSrc`: `calc` или `steam`). Дополнительно считается индекс баланса
  отзывов от −100 до +100 (поле `balance`).
- **Цена:** доллары США; игры с ценой 0 считаются бесплатными и образуют отдельный диапазон.
- **Скидка:** поле `discount` есть в данных, но не подтверждено, учтена ли скидка в цене, поэтому
  калькулятор принимает скидку вручную. _Решение по цене и скидке уточнить после проверки._
- **Статистика по годам и жанрам** считается по всем 25 817 играм, прошедшим фильтры, и лежит в `data/prices.json`.
  Числа игр в ценовых диапазонах и годах в выборке отражают метод отбора, а не структуру рынка.
- **Обложки** загружаются с серверов Steam внешними ссылками, в репозиторий не копируются; при ошибке
  показывается заглушка.

Расхождение между `pct_pos_total` и пересчётом у многих игр превышает 10 пунктов индекса баланса, значения сайта
могут отличаться от витрины Steam. Набор собран в марте 2025 года, сегодняшние цены и отзывы другие.

## Лицензии и источники изображений

- Код сайта: MIT (см. `LICENSE`).
- Данные: «Steam Games Dataset 2025» (Kaggle, MIT по данным страницы набора). В репозитории лежит только выборка.
- Обложки и скриншоты игр принадлежат Valve и правообладателям игр, подгружаются с серверов Steam.
- Шрифты: Rubik (SIL OFL 1.1), Roboto (Apache 2.0). Библиотеки: Chart.js и Swiper (MIT).
- Оформительские иллюстрации в `images/`: иллюстрации сгенерированы автором проекта, Клименко Александром Андреевичем, в сервисе [Raphael AI](https://raphael.app/ru) по промптам из [docs/illustration-prompts.md](docs/illustration-prompts.md); формат WebP. Фотографий и чужих материалов в оформлении нет.

## Локальный запуск

`fetch()` не работает при открытии файла двойным щелчком, нужен локальный сервер:

```
python -m http.server 8000
```

Затем открыть http://localhost:8000 (в Windows при проблемах с `python` попробуйте `py -m http.server 8000`).

## Ветки и работа в Git

Функции разрабатываются в ветках `feature/*` и вливаются в `main` через Pull Request. Релиз отмечен тегом `v1.0`.
Журнал решений: `docs/work-log.md`.
