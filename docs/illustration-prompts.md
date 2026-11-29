# Промпты для иллюстраций

Все 10 оформительских иллюстраций сайта сгенерированы автором проекта (Клименко Александр Андреевич) в сервисе Raphael AI: https://raphael.app/ru, ноябрь 2026. Ниже промпты, по которым они получены. Это нужно для воспроизводимости и для раздела об авторстве и лицензиях.

Каждая иллюстрация хранится в двух размерах: `images/illustration-<имя>-960.webp` (960×540) и `images/illustration-<имя>-480.webp` (480×270), соотношение сторон 16:9. Люди, текст и логотипы на картинках не используются.

## Общая часть промпта (одинакова для всех иллюстраций)

```
Flat vector illustration, clean modern game-industry style, soft gradients, dark navy background (#171A21 to #2B3A66), accent colors electric blue #1B9AF7, amber #E0A93B, violet #7A6CFF, muted green #5C7E10, subtle glow, minimal details, high contrast, no text, no letters, no logos, no people, 16:9, centered composition
```

## Описание сюжета каждой иллюстрации

Промпт = общая часть + сюжет.

| Файлы | Где используется | Сюжет (добавляется к общей части) |
|---|---|---|
| `illustration-hero1-480/960` | главная, слайд 1 | A sleek game controller floating at a slight angle, colorful buttons, soft violet-blue glow behind it, small abstract particles and geometric shapes around. |
| `illustration-hero2-480/960` | главная, слайд 2 | A mechanical gaming keyboard seen from above at a slight perspective, a few keys glowing blue and amber, dark teal-navy background, soft light reflection. |
| `illustration-hero3-480/960` | главная, слайд 3 | A gaming headset with a microphone, warm amber glow on the ear cups, dark brown-navy gradient background, soft round bokeh shapes. |
| `illustration-reading-480/960` | главная, блок «Как читать данные» | A magnifying glass with a golden star inside the lens, next to a simple bar chart card with blue and amber bars, symbolizing reviews and analytics. |
| `illustration-prices-480/960` | страница «Цены» | Price tags with abstract coins and a rising bar chart, a green tag and a violet tag floating above the bars, subtle grid lines in the background. |
| `illustration-platforms-480/960` | страница «Платформы» | Three devices side by side: a desktop monitor, a laptop and a PC tower, each with different colored glowing screens, symbolizing different operating systems, no operating system logos. |
| `illustration-catalog-480/960` | страница «Каталог» | A grid of six colorful game cover cards with a large magnifying glass over the grid and small filter sliders on the side, abstract placeholder art on cards. |
| `illustration-game-480/960` | страница игры | A large game card with a stylized mountain landscape under a violet-amber sunset sky, a row of golden rating stars below it and a small green price tag. |
| `illustration-wishlist-480/960` | страница «Список желаемого» | A checklist card with green check marks next to a calculator showing a discount, with a small red heart above them, warm violet-plum gradient background. |
| `illustration-about-480/960` | страница «О данных» | A stylized database cylinder connected by an arrow to a table card with a few highlighted cells, teal-navy background, symbolizing data processing. |

## Заметки

- Для страницы «Каталог» генератор сначала рисовал людей вместо карточек игр, поэтому в общую часть добавлено «no people», а в сюжет «abstract placeholder art on cards». Если при повторной генерации людей всё равно рисует, добавьте отрицательный промпт: `people, faces, characters, hands, text`.
- Генерация даёт разный результат при каждом запуске, поэтому повторный запуск промптов не вернёт те же самые файлы. Источником истины остаются готовые картинки в `images/`.
- Готовые изображения приведены к 16:9 и сжаты (WebP) для быстрой загрузки.
