import pytest
from package.sort_arr import bubble,merge_sort
from package.gen import gen_random,gen_sorted,gen_reverse,pochti_sort,gen_dupl
from package.stack import Stack
from package.errors import EmptyLst,NotList


def test_empty():
    arr = []
    assert len(bubble(arr)) == len(arr) == len(merge_sort(arr)) == 0


def test_one():
    arr = [1]
    assert len(arr) == len(bubble(arr))== 1


def test_sorted_input():
    arr = [1,2,3,4,5]
    assert bubble(arr) == arr == merge_sort(arr)


def test_reverse_input():
    arr = [5,4,3,2,1]
    assert bubble(arr) == arr[::-1] == merge_sort(arr)


def test_dupl():
    arr = [3,1,3,2,1,2]
    assert bubble(arr) == [1,1,2,2,3,3]
    assert merge_sort(arr) == [1,1,2,2,3,3]


def test_negative():
    arr = [-5,0,-3,7,-3]
    assert bubble(arr) == sorted(arr)
    assert merge_sort(arr) == sorted(arr)


def test_input():
    arr = [3,1,2]
    copy = list(arr)
    bubble(arr)
    merge_sort(arr)
    assert arr == copy


def test_random():
    arr = gen_random(50,24)
    assert bubble(arr) == merge_sort(arr) == sorted(arr)


def test_gen_seed():
    assert gen_random(100,24) == gen_random(100,24)
    assert gen_sorted(100,24) == gen_sorted(100,24)
    assert gen_reverse(100,24) == gen_reverse(100,24)
    assert pochti_sort(100,24) == pochti_sort(100,24)
    assert gen_dupl(100,24) == gen_dupl(100,24)


def test_gen_other_seed():
    assert gen_random(100,24) != gen_random(100,99)


def test_gen_types():
    assert gen_sorted(100,24) == sorted(gen_sorted(100,24))
    assert gen_reverse(100,24) == gen_sorted(100,24)[::-1]
    assert len(gen_dupl(100,24)) == 100
    assert len(set(gen_dupl(100,24))) == 3


def test_stack():
    s = Stack()
    assert not s
    assert len(s) == 0
    s.push(1)
    s.push(2)
    assert len(s) == 2
    assert bool(s)
    assert s.peek() == 2
    assert s.pop() == 2
    assert s.peek() == 1
    assert s.pop() == 1
    assert not s


def test_stack_empty():
    s = Stack()
    with pytest.raises(EmptyLst):
        s.pop()
    with pytest.raises(EmptyLst):
        s.peek()


def test_notlist():
    with pytest.raises(NotList):
        bubble(123)
    with pytest.raises(NotList):
        merge_sort("abc")