# Лаба 3: каталог медиатека на питоне.

Поля у MediaItem:

- item_id - строка, не пустая
- name - название, не пустое и не из пробелов
- category - категория (в каталоге film)
- year - год, целое, не из будущего вроде 2027
- mediatype - тип (movie)
- creator - кто сделал (Nolan, Marvel и тд)
- duration - длительность, целое больше нуля

Если что-то не так при создании - кидается CatalogError. Список кривых
вариантов есть в test_invalid_item, там всё видно: пустой id, пустое имя,
год строкой, длительность 0, длительность строкой и так далее.

## что внутри

- src/media/models.py - MediaItem, поля и проверки
- src/media/catalog.py - Catalog: add, get, remove, find_by_category,
  find_by_name, load, save, итерация по каталогу
- src/media/error.py - ошибки: CatalogError, CatalogTypeError, NotFoundErr,
  FileErr, DublicateError 
- src/media/__main__.py - работа с cli
- tests/test.py - pytest, 12 тестов
- catalog.json, test.json, test1.json, removecatalog.json - данные для тестов

## как поставить
pip install -e . - установка зависимостей в корневой папке
## тесты
python -m pytest -v -некоторые тесты могут не проходить валидацию так как во время защиты в файл для теста добавлялись поля