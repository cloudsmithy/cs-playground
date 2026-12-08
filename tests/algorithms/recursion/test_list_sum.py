"""listsum 的单元测试。"""

import pytest

from algorithms.recursion.list_sum import listsum


# ---------- 基本情况 ----------
def test_empty_list_is_zero():
    """空列表的和是 0，和内置 sum 一样。"""
    assert listsum([]) == 0


def test_single_element():
    """只有一个元素，和就是它自己。"""
    assert listsum([7]) == 7


# ---------- 多个元素 ----------
def test_book_example():
    """书上的例子：[1, 3, 5, 7, 9] 的和是 25。"""
    assert listsum([1, 3, 5, 7, 9]) == 25


def test_zeros():
    """全是 0，和是 0。"""
    assert listsum([0, 0, 0]) == 0


def test_negative_numbers():
    """有负数时正负抵消。"""
    assert listsum([-3, 5, -2]) == 0
    assert listsum([-1, -2, -3]) == -6


def test_does_not_change_list():
    """求和不修改原列表。"""
    nums = [1, 2, 3]
    listsum(nums)
    assert nums == [1, 2, 3]


@pytest.mark.parametrize(
    "nums",
    [[], [0], [1], [1, 2], [5, -5, 10], list(range(50))],
)
def test_matches_builtin_sum(nums):
    """各种列表的结果都和内置 sum 一样。"""
    assert listsum(nums) == sum(nums)
