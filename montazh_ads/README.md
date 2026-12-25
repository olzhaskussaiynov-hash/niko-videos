# Рекламные рилсы для @montazh.claude

Шаблон «7 плагинов» (стиль 9): `s_ru.py`/`s_kz.py` — реплики, `lumean.py` — озвучка (env SCRIPT, VODIR, LANG_CODE; ключ ~/.lumean_key),
`r9.py ru|kz` — видео v9_{lang}.mp4 + tl_{lang}.json, `mix.py ru|kz` — голос+музыка+sfx → plugins7_{lang}.mp4.
Для новых тем копировать r9.py и менять пункты/мини-интерфейсы. Детские/семейные видео сюда НЕ класть.

## Универсальный «список-рилс» (стили 1, 2, 4)
`rlist.py <конфиг>` + `mixlist.py <конфиг>`. Конфиг (примеры в `configs/`): STYLE (1 тёмный салатовый / 2 светлая студия / 4 мягкий моушн), LANG, LINES (озвучка, числа словами), SUBS (субтитры), SCENES (hook → пункты → cta с МОНТАЖ).
Запуск из папки с конфигом: `PYTHONPATH=. SCRIPT=c_x VODIR=vo_c_x LANG_CODE=ru python3 ../lumean.py`, затем `python3 ../rlist.py c_x preview` (лист кадров), `python3 ../rlist.py c_x && python3 ../mixlist.py c_x` → final_c_x.mp4.
Первую фразу каждого рилса брать из hooks_ru.md (60 хуков), подставляя тему.
