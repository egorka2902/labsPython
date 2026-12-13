import pytest
from package.sort_arr import bubble,merge_sort


def emptytest():
    arr = []
    assert len(bubble(arr)) == 0