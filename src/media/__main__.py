
import argparse
import json

from .catalog import Catalog
from .error import CatalogError, EmptyFile
from .models import MediaItem


def do_add(args, cat):
    if args.item_file is None:
        raise CatalogError("нужен путь к json файлу")

    try:
        with open(args.item_file, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        raise CatalogError(f"файл не найден:{args.item_file}")
    except json.JSONDecodeError:
        raise CatalogError(f"не получилось прочитать json: {args.item_file}")

    if isinstance(data, list):
        if len(data) == 0:
            raise EmptyFile("в файле пустой список")
        raw = data[0]
    else:
        raw = data

    try:
        item = MediaItem.fromdict(raw)
    except Exception as e:
        raise CatalogError(f"невалидный элемент: {e}")

    cat.add(item)
    cat.save(args.path)
    print("добавил:", item.item_id)


def do_get(args, cat):
    if args.item_id is None:
        raise CatalogError("нужен --item-id")
    item = cat.get(args.item_id)
    print(item)


def do_remove(args, cat):
    if args.item_id is None:
        raise CatalogError("нужен --item-id")
    cat.remove(args.item_id)
    cat.save(args.path)
    print("удалил:", args.item_id)


def do_len(args, cat):
    try:
        cat.load(args.path)
        print(len(cat))
    except Exception as e:
        print(e)

def do_list(args, cat):
    for item in cat:
        print(item.item_id, item.name, item.category)


def do_save(args, cat):
    cat.save(args.path)
    print("сохранил в", args.path)


def do_load(args, cat):
    cat.load(args.path)
    print("загрузил из", args.path)
    print("всего объектов:", len(cat))


def main():
    parser = argparse.ArgumentParser(prog="python -m media")

    sub = parser.add_subparsers(dest="command", required=True)

    def add_common(p):
        p.add_argument("--path", default="catalog.json", help="путь к каталогу (json)")
        p.add_argument("--item-id", default=None)

    p_add = sub.add_parser("add")
    p_add.add_argument("item_file", nargs="?", default=None, help="json файл с одним элементом")
    add_common(p_add)
    p_add.set_defaults(func=do_add)

    p_get = sub.add_parser("get")
    add_common(p_get)
    p_get.set_defaults(func=do_get)

    p_remove = sub.add_parser("remove")
    add_common(p_remove)
    p_remove.set_defaults(func=do_remove)

    p_len = sub.add_parser("len")
    add_common(p_len)
    p_len.set_defaults(func=do_len)

    p_list = sub.add_parser("list")
    add_common(p_list)
    p_list.set_defaults(func=do_list)

    p_save = sub.add_parser("save")
    add_common(p_save)
    p_save.set_defaults(func=do_save)

    p_load = sub.add_parser("load")
    add_common(p_load)
    p_load.set_defaults(func=do_load)

    args = parser.parse_args()

    cat = Catalog()

    if args.command != "load":
        try:
            cat.load(args.path)
        except Exception as e:
            raise e(f"ошибка {e}")

    try:
        args.func(args, cat)
    except Exception as e:
        print(f"ошибка: {e}")


if __name__ == "__main__":
    main()
