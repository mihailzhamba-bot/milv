# 🔴 Блокировки брендов парфюмерии на WB

> Детальный анализ 100 HARD_BLOCK + 15 IP_RISK_SANCTIONED брендов

---

## Тип 1: Санкционные бренды (IP-риск, серый импорт затруднён)

Топ-15 по выручке (все падают):

| # | Бренд | Выручка 180д | Рост 30д | SKU | Сигналы |
|---|-------|--------------|----------|-----|---------|
| 3 | Dior | 463.7 млн ₽ | -40.7% | 23,869 | 4_stock_no_sale,5_sanctioned |
| 4 | lacoste | 434.8 млн ₽ | -24.6% | 23,214 | 4_stock_no_sale,5_sanctioned |
| 5 | GIVENCHY | 400.1 млн ₽ | -29.9% | 14,374 | 4_stock_no_sale,5_sanctioned |
| 6 | VERSACE | 326.9 млн ₽ | -54.8% | 23,628 | 4_stock_no_sale,5_sanctioned |
| 8 | Chanel | 272.9 млн ₽ | -30.1% | 29,734 | 4_stock_no_sale,5_sanctioned |
| 35 | CAROLINA HERRERA | 152.2 млн ₽ | -56.4% | 11,632 | 4_stock_no_sale,5_sanctioned |
| 46 | Giorgio Armani | 120.6 млн ₽ | -40.3% | 12,245 | 4_stock_no_sale,5_sanctioned |
| 54 | NARCISO RODRIGUEZ | 106.1 млн ₽ | -58.6% | 3,392 | 4_stock_no_sale,5_sanctioned |
| 55 | GUERLAIN | 101.5 млн ₽ | -39.2% | 8,240 | 4_stock_no_sale,5_sanctioned |
| 69 | PACO RABANNE | 87.7 млн ₽ | -28.2% | 17,027 | 4_stock_no_sale,5_sanctioned |
| 94 | Hermes | 59.4 млн ₽ | -41.9% | 5,680 | 4_stock_no_sale,5_sanctioned |
| 176 | LACOSTE PARFUMS | 30.1 млн ₽ | -38.7% | 858 | 4_stock_no_sale,5_sanctioned |
| 264 | GIVENCHY Parfums | 15.6 млн ₽ | -54.8% | 452 | 4_stock_no_sale,5_sanctioned |
| 287 | Boucheron | 13.0 млн ₽ | -36.3% | 565 | 4_stock_no_sale,5_sanctioned |
| 939 | TOM FORD PARFUMES | 153K ₽ | -45.0% | 166 | 4_stock_no_sale,5_sanctioned |


**Паттерн:** У всех signal 4 (balance > 0 + низкая выручка 30д). Это значит товары ещё на складах WB, но продажи падают. Серый импорт сократился, новых поставок нет.

**Прогноз:** через 60-90 дней остатки распродадутся, продажи упадут ещё на 30-50%. Цены на остатки могут взлетать (скармливать спрос).

---

## Тип 2: WB-баны за контрафакт (точечно)

Бренды с zero_tail_days ≥ 14 (нулевой хвост продаж):

| # | Бренд | Выручка 180д | Рост | Хвост | Сигналы |
|---|-------|--------------|------|-------|---------|
| 13 | Yves Saint Laurent | 234.2 млн ₽ | -71.7% | 0 дн | 1_drop,4_stock_no_sale,5_sanctioned |
| 33 | Creed | 167.0 млн ₽ | -85.3% | 0 дн | 1_drop,4_stock_no_sale,5_sanctioned |
| 42 | CALVIN KLEIN | 130.1 млн ₽ | -65.5% | 0 дн | 1_drop,4_stock_no_sale,5_sanctioned |
| 64 | TOM FORD | 91.5 млн ₽ | -92.2% | 0 дн | 1_drop,4_stock_no_sale,5_sanctioned |
| 74 | DOLCE&GABBANA | 83.4 млн ₽ | -100.0% | 69 дн | 1_drop,3_hard_tail |
| 82 | Perfume One | 71.1 млн ₽ | -100.0% | 98 дн | 1_drop,3_hard_tail,4_stock_no_sale |
| 92 | Rabanne | 62.3 млн ₽ | -99.5% | 6 дн | 1_drop,4_stock_no_sale,5_sanctioned |
| 95 | Armani | 59.2 млн ₽ | -63.1% | 0 дн | 1_drop,4_stock_no_sale,5_sanctioned |
| 159 | Narciso | 34.2 млн ₽ | -96.2% | 2 дн | 1_drop,4_stock_no_sale,5_sanctioned |
| 162 | Toilet Water Craft | 33.3 млн ₽ | -100.0% | 98 дн | 1_drop,3_hard_tail |
| 173 | Perfume Water Ultra | 30.2 млн ₽ | -100.0% | 98 дн | 1_drop,3_hard_tail |
| 189 | Husab perfeme | 27.7 млн ₽ | -100.0% | 36 дн | 1_drop,3_hard_tail,4_stock_no_sale |
| 227 | Amouage. | 20.0 млн ₽ | -100.0% | 78 дн | 1_drop,3_hard_tail,4_stock_no_sale |
| 236 | PerfumsampleCorp | 18.8 млн ₽ | -100.0% | 55 дн | 1_drop,3_hard_tail |
| 368 | Diesel | 8.7 млн ₽ | -61.0% | 1 дн | 1_drop,4_stock_no_sale,5_sanctioned |
| 373 | Byredo Bal d'Afrique | 8.4 млн ₽ | -60.1% | 23 дн | 1_drop,3_hard_tail |
| 377 | Calvin-Klein! | 8.2 млн ₽ | -100.0% | 54 дн | 1_drop,3_hard_tail,4_stock_no_sale |
| 393 | Versace Parfum | 7.1 млн ₽ | -41.6% | 18 дн | 3_hard_tail,4_stock_no_sale,5_sanctioned |
| 397 | Magie Noire de parfume | 7.0 млн ₽ | -100.0% | 48 дн | 1_drop,3_hard_tail |
| 469 | Superdose | 4.3 млн ₽ | -100.0% | 57 дн | 1_drop,3_hard_tail |


**Паттерн:** Бренды типа "Perfume One", "Toilet Water Craft", "Perfume Water Ultra", "Selective Perfume Prime", "Magie Noire", "TIZIANA TERENZI PARFUMS", "KO&KO PARFUME", "TOM FORD PARFUME" — это российские реплики с **прямыми нарушениями trademark**. WB их точечно блокирует → 100% падение + 50-130 дней нулевого хвоста.

**Анти-паттерн для 1st-original:** НЕ повторять. Если делать СТМ-реплику, использовать уникальный брендинг, а не "Tom Ford Parfume".

---

## Тип 3: Бренды-призраки (вариации написания санкционных)

В датасете встречаются:
- `DOLCE&GABBANA` (-100%, 69 дней хвоста) vs `Dolce & Gabbana` (отдельно)
- `Calvin-Klein!` (-100%, 54 дня хвоста) vs `CALVIN KLEIN`
- `TOM FORD PARFUME` vs `TOM FORD`
- `Versace Parfum` (-42%, 18 дней хвоста)
- `LACOSTE PARFUMS`, `GIVENCHY Parfums`

Эти "бренды" — серые реплики, WB регулярно их чистит.

---

## Действия для 1st-original

1. **Проверить остатки** санкционных в текущем ассортименте (через FBO/FBS Stock Report WB)
2. **Спланировать распродажу** остатков Dior/Chanel/YSL/Tom Ford в течение 30-60 дней, пока они ещё продаются
3. **Не закупать** санкционные люксовые бренды через новые поставки — тренд вниз необратим
4. **Избегать** "брендов-призраков" в закупке
