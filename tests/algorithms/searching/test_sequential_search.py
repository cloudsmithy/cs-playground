"""sequentialSearch、orderedSequentialSearch 的单元测试。"""

import pytest

from algorithms.searching.sequential_search import (
    orderedSequentialSearch,
    sequentialSearch,
)


# ---------- sequentialSearch：找得到 ----------
@pytest.mark.parametrize("item", [5, 1, 9])
def test_sequential_found_at_head_middle_tail(item):
    """元素在开头、中间、末尾都能找到。"""
    assert sequentialSearch([5, 3, 1, 7, 9], item) is True


def test_sequential_single_element_found():
    """只有一个元素，就是要找的。"""
    assert sequentialSearch([4], 4) is True


def test_sequential_unsorted_list():
    """不要求有序：乱序列表里也能找到。"""
    assert sequentialSearch([3, 8, 1, 9, 2], 2) is True


def test_sequential_duplicates():
    """有重复元素时也返回 True。"""
    assert sequentialSearch([2, 7, 2, 7], 7) is True


# ---------- sequentialSearch：找不到 ----------
def test_sequential_empty_list():
    """空列表里什么都找不到。"""
    assert sequentialSearch([], 1) is False


def test_sequential_single_element_not_found():
    """只有一个元素，但不是要找的。"""
    assert sequentialSearch([4], 5) is False


def test_sequential_missing():
    """多个元素，都不等于 item。"""
    assert sequentialSearch([5, 3, 1, 7, 9], 4) is False


# ---------- sequentialSearch：假值和类型 ----------
@pytest.mark.parametrize("item", [None, 0, ""])
def test_sequential_falsy_items_found(item):
    """None、0、空字符串这类假值也能被找到。"""
    assert sequentialSearch(["a", None, 0, ""], item) is True


def test_sequential_none_not_in_list():
    """列表里没有 None，找 None 返回 False，不会把 0、空字符串当成 None。"""
    assert sequentialSearch([0, "", False], None) is False


def test_sequential_strings():
    """字符串列表也能找。"""
    assert sequentialSearch(["cat", "dog", "fish"], "dog") is True
    assert sequentialSearch(["cat", "dog", "fish"], "bird") is False


def test_sequential_does_not_change_list():
    """查找不修改原列表。"""
    alist = [3, 1, 2]
    sequentialSearch(alist, 1)
    assert alist == [3, 1, 2]


# ---------- orderedSequentialSearch：找得到 ----------
@pytest.mark.parametrize("item", [1, 5, 9])
def test_ordered_found_at_head_middle_tail(item):
    """元素在开头、中间、末尾都能找到。"""
    assert orderedSequentialSearch([1, 3, 5, 7, 9], item) is True


def test_ordered_single_element_found():
    """只有一个元素，就是要找的。"""
    assert orderedSequentialSearch([4], 4) is True


def test_ordered_duplicates():
    """有重复元素时也返回 True。"""
    assert orderedSequentialSearch([1, 2, 2, 2, 3], 2) is True


def test_ordered_negative_and_zero():
    """负数和 0 也能找到。"""
    assert orderedSequentialSearch([-5, -1, 0, 0, 8], 0) is True
    assert orderedSequentialSearch([-5, -1, 0, 0, 8], -5) is True


# ---------- orderedSequentialSearch：找不到 ----------
def test_ordered_empty_list():
    """空列表里什么都找不到。"""
    assert orderedSequentialSearch([], 1) is False


def test_ordered_smaller_than_all():
    """比第一个元素还小：第一个就比 item 大，马上停下。"""
    assert orderedSequentialSearch([3, 5, 7], 1) is False


def test_ordered_between_elements():
    """落在两个元素之间：碰到比它大的就停下。"""
    assert orderedSequentialSearch([1, 3, 5, 7], 4) is False


def test_ordered_larger_than_all():
    """比最后一个元素还大：走完整个列表也没找到。"""
    assert orderedSequentialSearch([1, 3, 5], 9) is False


def test_ordered_single_element_not_found():
    """只有一个元素，比 item 大或小都找不到。"""
    assert orderedSequentialSearch([4], 3) is False
    assert orderedSequentialSearch([4], 5) is False


# ---------- orderedSequentialSearch：提前停下 ----------
class CountingInt(int):
    """会记录自己被比较了几次的整数，用来确认提前停下。"""

    compared = 0

    def __eq__(self, other):
        CountingInt.compared += 1
        return int(self) == other

    def __gt__(self, other):
        CountingInt.compared += 1
        return int(self) > other

    __hash__ = int.__hash__


def test_ordered_stops_early():
    """碰到比 item 大的元素就停，后面的元素一个都不再看。"""
    alist = [CountingInt(n) for n in range(1, 101)]
    CountingInt.compared = 0
    assert orderedSequentialSearch(alist, 2.5) is False
    # 只看了 1、2、3 三个元素，每个最多比 2 次（== 和 >），远少于 100 个
    assert CountingInt.compared <= 6


# ---------- 两个函数结果一致 ----------
@pytest.mark.parametrize(
    ("alist", "item"),
    [
        ([], 0),
        ([1], 1),
        ([1], 0),
        ([1, 2, 3], 2),
        ([1, 2, 3], 4),
        ([1, 3, 5], 2),
        ([-3, 0, 0, 7], 0),
        (["a", "b", "c"], "b"),
    ],
)
def test_ordered_matches_unordered_and_in(alist, item):
    """在有序列表上，两个函数的结果都和 Python 的 ``in`` 一样。"""
    assert orderedSequentialSearch(alist, item) is (item in alist)
    assert sequentialSearch(alist, item) is (item in alist)
