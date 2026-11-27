import pytest
import json
from media.catalog import Catalog
from media.models import MediaItem
from media.error import DublicateError

def test_dubl():
    try:
        cat = Catalog()
        cat.load("catalog.json")

        with open("test1.json", encoding="utf-8") as f:
            data = json.load(f)

        cat.add(MediaItem.fromdict(data))

    except Exception as e:
        assert isinstance(e, DublicateError)