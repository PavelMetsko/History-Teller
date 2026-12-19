# Византия · локальная версия главы 9

[План](../../docs/countries/byzantium-plan.md) и [общий стандарт](../../docs/history-scope.md). Старые задания и ключ покупки byzantium сохранены. Сборка не меняет Content. До публикации нужно проверить на телефонах доступ по старой покупке и отдельно решить, как перенести прогресс.

## Идентификаторы

В a.txt … f.txt порядок записей определяет порядок игры. Номер в заголовке постоянный внутри файла. На каждый блок отведено пространство ключей, например c №37 получает bz_2037. Он идёт после c №11, перед c №12. Не пересортировывайте файл по ключу. Для новой вставки используйте свободный номер и обновите оба протокола ревью. Текущие числа уровней по блокам — 24, 34, 37, 35, 33, 32. Квот нет.

В check1-*.txt записаны замечания слепого чтения, в check2-*.txt — независимого повторного прохода. Ключи в films.txt и stage.py соответствуют числовой части bz_ID, номера в HTML показывают позицию в главе.

## Сборка из корня проекта

Нужны Python 3, Node, WebP CLI, FFmpeg, Clang, Cairo и pkg-config. Исходные листы из generated_images перечислены в atlas.list. Часть предметов, один лист персонажей и музыка используются совместно с Италией. После изменения листа переимпортируйте его с явным ключом, например node tools/byzantium_redesign/atlas.js b2. После изменения движения или рисунков пересоберите соответствующие фильмы.

```sh
V=tools/byzantium_redesign
node "$V/atlas.js"
python3 "$V/build.py"
python3 "$V/movies.py"
python3 "$V/preview.py"
python3 "$V/review.py"
python3 "$V/report.py"
python3 tools/chapter_review.py byzantium --languages ru vi en --content dist/byzantium-source
python3 "$V/reel.py" ru
```

Команда bash tools/byzantium_redesign/check.sh android/app/build/tmp/kotlin-classes/debug запускает проверку движка с собранными классами Android на Mac. Для быстрой проверки до рендера используйте build.py --logic и укажите dist/byzantium-logic вторым аргументом check.sh.

Пакет dist/byzantium-preview предназначен для локального теста одной главы. Автономный отчёт docs/countries/byzantium-review.html показывает тексты и успешные сцены без звука. Видеопример dist/HistoryTeller-Byzantium-ru.mp4 содержит три фрагмента с русскими подписями.
