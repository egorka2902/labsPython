import json

from media.catalog import Catalog
from media.error import (
    CatalogError,
    CatalogTypeError,
    DublicateError,
    FileErr,
    NotFoundErr,
)
from media.models import MediaItem


def test_dubl():
    try:
        cat = Catalog()
        cat.load("catalog.json")

        with open("test1.json", encoding="utf-8") as f:
            data = json.load(f)

        cat.add(MediaItem.fromdict(data))

    except DublicateError as e:
        assert isinstance(e, DublicateError)


def test_valid_item():
    item = MediaItem("item-1", "Inception", "film", 2010, "movie", "Nolan", 148)
    assert item.item_id == "item-1"
    assert item.name == "Inception"
    assert item.category == "film"
    assert item.year == 2010
    assert item.mediatype == "movie"
    assert item.creator == "Nolan"
    assert item.duration == 148


def test_invalid_item():
    bad = [
        lambda: MediaItem("", "Inception", "film", 2010, "movie", "Nolan", 148),
        lambda: MediaItem("item-1", "   ", "film", 2010, "movie", "Nolan", 148),
        lambda: MediaItem("item-1", "Inception", "", 2010, "movie", "Nolan", 148),
        lambda: MediaItem("item-1", "Inception", "film", 2027, "movie", "Nolan", 148),
        lambda: MediaItem("item-1", "Inception", "film", "2010", "movie", "Nolan", 148),
        lambda: MediaItem("item-1", "Inception", "film", 2010, "", "Nolan", 148),
        lambda: MediaItem("item-1", "Inception", "film", 2010, "movie", "", 148),
        lambda: MediaItem("item-1", "Inception", "film", 2010, "movie", "Nolan", 0),
        lambda: MediaItem("item-1", "Inception", "film", 2010, "movie", "Nolan", "148"),
    ]
    for make_bad in bad:
        try:
            make_bad()
        except CatalogError as e:
            assert isinstance(e, CatalogError)


def test_add():
    cat = Catalog()
    item = MediaItem("item-1", "Inception", "film", 2010, "movie", "Nolan", 148)
    cat.add(item)
    assert len(cat) == 1
    assert "item-1" in cat

    try:
        cat.add("это не MediaItem")
    except CatalogTypeError as e:
        assert isinstance(e, CatalogTypeError)


def test_get():
    cat = Catalog()
    item = MediaItem("item-1", "Inception", "film", 2010, "movie", "Nolan", 148)
    cat.add(item)
    assert cat.get("item-1") is item

    try:
        cat.get("нет такого")
    except NotFoundErr as e:
        assert isinstance(e, NotFoundErr)


def test_remove():
    cat = Catalog()
    item = MediaItem("item-1", "Inception", "film", 2010, "movie", "Nolan", 148)
    cat.add(item)
    cat.remove("item-1")
    assert len(cat) == 0
    assert "item-1" not in cat

    try:
        cat.remove("item-1")
    except CatalogError as e:
        assert isinstance(e, CatalogError)


def test_find_by_category_and_name():
    cat = Catalog()
    cat.load("catalog.json")

    by_cat = cat.find_by_category("film")
    assert len(by_cat) == 3
    assert all(i.category == "film" for i in by_cat)
    assert [i.item_id for i in cat.find_by_category("FILM")] == [i.item_id for i in by_cat]

    by_name = cat.find_by_name("avengers")
    assert len(by_name) == 2
    assert by_name[0].item_id == "goyda"

    try:
        cat.find_by_category("music")
    except CatalogError as e:
        assert isinstance(e, CatalogError)

    try:
        cat.find_by_name("нет такого названия")
    except CatalogError as e:
        assert isinstance(e, CatalogError)


def test_iteration_order():
    cat = Catalog()
    cat.load("catalog.json")
    assert [i.item_id for i in cat] == ["1489", "goyda","123"]

    cat2 = Catalog()
    cat2.add(MediaItem("second", "B", "film", 2011, "movie", "Y", 120))
    cat2.add(MediaItem("first", "A", "film", 2010, "movie", "X", 100))
    assert [i.item_id for i in cat2] == ["second", "first"]


def test_round_trip_json():
    path = "tmp_roundtrip.json"
    empty_path = "tmp_empty.json"
    cat = Catalog()
    cat.load("catalog.json")
    cat.save(path)

    cat2 = Catalog()
    cat2.load(path)

    assert len(cat2) == len(cat)
    assert [i.todict() for i in cat2] == [i.todict() for i in cat]

    empty = Catalog()
    empty.save(empty_path)
    cat3 = Catalog()
    cat3.load(empty_path)
    assert len(cat3) == 0


def test_broken_json():
    path = "tmp_broken.json"
    with open(path, "w", encoding="utf-8") as f:
        f.write('{"format_version": 1, "items": [ {oo')

    cat = Catalog()
    try:
        cat.load(path)
    except FileErr as e:
        assert isinstance(e, FileErr)


def test_unknown_version():
    path = "tmp_version.json"
    for data in ({"format_version": 999, "items": []}, {"items": []}):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f)

        cat = Catalog()
        try:
            cat.load(path)
        except FileErr as e:
            assert isinstance(e, FileErr)


def test_no_partial_changes_after_load_error():
    paths = ["tmp_partial1.json", "tmp_partial2.json"]
    good = MediaItem("new-1", "New", "film", 2010, "movie", "X", 100)
    bad_value = {"item_id": "new-2", "name": "Bad", "category": "film", "year": 3000, "mediatype": "movie", "creator": "X", "duration": 100}

    with open(paths[0], "w", encoding="utf-8") as f:
        json.dump({"format_version": 1, "items": [good.todict(), bad_value]}, f, ensure_ascii=False)
    with open(paths[1], "w", encoding="utf-8") as f:
        json.dump({"format_version": 1, "items": [good.todict(), good.todict()]}, f, ensure_ascii=False)

    cat = Catalog()
    cat.load("catalog.json")
    before = dict(cat.items)

    for path, error in ((paths[0], CatalogTypeError), (paths[1], DublicateError)):
        try:
            cat.load(path)
        except error as e:
            assert isinstance(e, error)

        assert dict(cat.items) == before
        assert [i.item_id for i in cat] == ["1489", "goyda","123"]
        assert cat.get("1489") is before["1489"]
        assert len(cat) == 3
        assert "new-1" not in cat