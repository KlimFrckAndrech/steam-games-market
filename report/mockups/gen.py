HDR='<header class="hdr"><div class="page"><span class="logo">Steam Games Market</span><nav class="nav">{}</nav><span class="btn">☾ / ☀ Тема</span><span class="burger">☰</span></div></header>'
items=["Главная","Каталог","Цены и отзывы","Платформы","Список желаемого","О данных"]
FTR='<footer class="ftr"><div class="page"><div>© Клименко А.А., ПГУ им. Т.Г. Шевченко, 2026<br>Данные: Kaggle Steam Games Dataset 2025</div><div>О данных · Источники изображений · GitHub</div></div></footer>'
def hdr(i):
    return HDR.format("".join('<span%s>%s</span>'%(' style="border-bottom:3px solid #555;font-weight:700"' if k==i else "",t) for k,t in enumerate(items)))
def card(n=1,extra=""):
    return "".join('<div class="card"><div class="img">Обложка</div><b>Название игры</b><div><span class="tag">Жанр</span><span class="tag">Windows</span><span class="tag">RU</span></div><div class="scale" style="margin:8px 0"></div><div style="display:flex;justify-content:space-between"><span>Отзывы 85 %%</span><b>$19,99</b></div>%s</div>'%extra for _ in range(n))
def lines(n=3): return '<div class="line"></div><div class="line m"></div><div class="line s"></div>'*(n//3 or 1)
def bars(h): return '<div class="panel chart"><div class="bar">'+"".join('<i style="height:%d%%"></i>'%x for x in h)+'</div></div>'
def doc(title,i,body):
    return '<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Макет: %s</title><link rel="stylesheet" href="mock.css"></head><body>%s<main class="page">%s</main>%s</body></html>'%(title,hdr(i),body,FTR)
P={}
P["index"]=doc("Главная",0,f'''
<section class="hero"><div><div class="h1">Рынок игр Steam в цифрах</div>{lines(3)}<p class="note">Заголовок, короткое описание выборки (1 536 игр)</p><br><span class="btn">Открыть каталог</span> <span class="btn">Цены и отзывы</span></div><div class="img">Коллаж обложек (первый экран)</div></section>
<section class="sec"><div class="h2">Лучшие по отзывам</div><div class="slider">{card(4)}</div><div class="dots">● ○ ○ ○</div><p class="note">Слайдер Swiper: стрелки, точки, управление с клавиатуры</p></section>
<section class="sec"><div class="h2">Новинки</div><div class="grid g4">{card(4)}</div></section>
<section class="sec"><div class="h2">Как читать цену и отзывы</div><div class="grid g3"><div class="panel"><b>Цена</b>{lines(3)}</div><div class="panel"><b>Доля положительных отзывов</b>{lines(3)}</div><div class="panel"><b>Ограничения выборки</b>{lines(3)}</div></div></section>
<section class="sec"><div class="h2">Вопросы и ответы о выборке</div><div class="panel">▸ Откуда данные?</div><div class="panel" style="margin-top:8px">▸ Почему только 1 536 игр?</div><div class="panel" style="margin-top:8px">▸ Как обновляется цена?</div></section>
<section class="sec" style="text-align:center"><span class="btn">Перейти в каталог →</span></section>''')
P["catalog"]=doc("Каталог",1,f'''
<div class="h1">Каталог игр</div><div class="lbl">Поиск по названию</div><div class="field">Введите название…</div>
<div class="cols" style="margin-top:20px"><aside class="panel"><b>Фильтры</b><div class="lbl">Цена</div><div class="field">Любая ▾</div><div class="lbl">Жанр</div><div class="field">Любой ▾</div><div class="lbl">Платформа</div>☐ Windows<br>☐ macOS<br>☐ Linux<div class="lbl">Язык</div>☐ Есть русский язык<div class="lbl">Год выхода</div><div style="display:flex;gap:6px"><div class="field" style="flex:1">С ▾</div><div class="field" style="flex:1">По ▾</div></div><br><span class="btn">Сбросить</span></aside>
<section><div style="display:flex;justify-content:space-between;align-items:center"><span>Найдено: 1 536 игр</span><span class="field" style="margin:0">Сортировка ▾</span></div><br><div class="grid g3">{card(6)}</div><div class="pager"><span>‹</span><span><b>1</b></span><span>2</span><span>3</span><span>…</span><span>›</span></div><p class="note">Клик по карточке открывает окно быстрого просмотра, кнопка «Подробнее» ведёт на страницу игры</p></section></div>''')
P["game"]=doc("Карточка игры",1,f'''
<p style="margin:16px 0;font-size:14px">Главная › Каталог › Название игры</p>
<div class="grid g2"><div class="img" style="height:320px">Обложка игры</div><div><div class="h1" style="margin-top:0">Название игры</div><span class="tag">Жанр</span><span class="tag">Windows</span><span class="tag">macOS</span><span class="tag">Русский язык: есть</span><div class="h2">$19,99</div><div class="lbl">Доля положительных отзывов</div><div class="scale"></div><span>85 % (12 340 отзывов)</span><br><br><span class="btn">♡ В список желаемого</span></div></div>
<section class="sec"><div class="h2">Описание</div>{lines(6)}</section>
<section class="sec"><div class="h2">Скриншоты</div><div class="grid g3"><div class="img" style="height:140px">Скриншот</div><div class="img" style="height:140px">Скриншот</div><div class="img" style="height:140px">Скриншот</div></div></section>
<section class="sec"><div class="h2">Похожие игры</div><div class="grid g4">{card(4)}</div></section>''')
P["prices"]=doc("Цены и отзывы",2,f'''
<div class="h1">Цены и отзывы</div>{lines(3)}
<section class="sec"><div class="h2">Цена и доля положительных отзывов</div>{bars([40,60,75,70,55,45])}<p class="note">Диаграмма Chart.js: средняя доля отзывов по ценовым диапазонам</p></section>
<section class="sec"><div class="grid g2"><div><div class="h2" style="margin-top:0">Игр по годам выхода</div>{bars([20,35,50,80,95,70])}</div><div><div class="h2" style="margin-top:0">Игр по жанрам</div>{bars([90,70,55,40,30,15])}</div></div></section>
<section class="sec"><div class="h2">Наблюдения</div><div class="panel">{lines(6)}</div></section>''')
P["platforms"]=doc("Платформы",3,f'''
<div class="h1">Платформы и русский язык</div>{lines(3)}
<section class="sec"><div class="grid g2"><div><div class="h2" style="margin-top:0">Доли платформ</div><div class="panel"><div class="pie"></div><div style="text-align:center">■ Windows &nbsp; ■ macOS &nbsp; ■ Linux</div></div></div><div><div class="h2" style="margin-top:0">Русский язык по годам</div>{bars([25,30,40,50,60,65])}</div></div></section>
<section class="sec"><div class="h2">Отзывы: с русским языком и без</div><div class="grid g2"><div class="panel"><b>С русским языком</b><div class="scale" style="margin:8px 0"></div>{lines(3)}</div><div class="panel"><b>Без русского языка</b><div class="scale" style="margin:8px 0"></div>{lines(3)}</div></div></section>
<section class="sec"><div class="h2">Наблюдения</div><div class="panel">{lines(6)}</div></section>''')
P["wishlist"]=doc("Список желаемого",4,f'''
<div class="h1">Список желаемого</div><p>Сохраняется в браузере, до 10 игр.</p>
<div class="cols cols2" style="margin-top:20px"><section>
{"".join('<div class="row"><div class="img">Обложка</div><div style="flex:1"><b>Название игры %d</b><br><span class="tag">Жанр</span></div><b>$19,99</b><span class="btn">✕</span></div>'%k for k in (1,2,3,4))}
<p class="note">Пустое состояние: «Список пока пуст» и ссылка на каталог</p></section>
<aside class="panel"><b>Калькулятор</b><div class="lbl">Скидка, %</div><div class="field">20</div><div class="lbl">Часов игры (оценка)</div><div class="field">40</div><div class="lbl">Итого со скидкой</div><div class="field" style="color:#222"><b>$63,99</b></div><div class="lbl">Стоимость часа</div><div class="field" style="color:#222"><b>$1,60</b></div><p class="note">Скидка вводится вручную</p></aside></div>''')
P["about"]=doc("О данных",5,f'''
<div class="h1">О данных</div>
<section class="sec"><div class="h2">Источник и версия набора</div><div class="panel">{lines(3)}</div></section>
<section class="sec"><div class="h2">Подготовка данных и выборка</div><div class="panel">{lines(6)}</div></section>
<section class="sec"><div class="h2">Ограничения</div><div class="panel">{lines(6)}</div></section>
<section class="sec"><div class="h2">Глоссарий</div><div class="grid g2"><div class="panel"><b>Термин</b>{lines(3)}</div><div class="panel"><b>Термин</b>{lines(3)}</div><div class="panel"><b>Термин</b>{lines(3)}</div><div class="panel"><b>Термин</b>{lines(3)}</div></div></section>
<section class="sec"><div class="h2">Авторы, лицензии, источники изображений</div><div class="panel">{lines(6)}</div></section>''')
for k,v in P.items(): open(k+".html","w",encoding="utf-8").write(v)
