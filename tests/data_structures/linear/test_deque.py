"""Deque 的单元测试：覆盖初始状态、两端的添加和移除、顺序和实例隔离。"""

import pytest

from data_structures.linear.deque import Deque


@pytest.fixture
def deque():
    """每个测试拿到一个全新的空双端队列，避免测试之间互相污染。"""
    return Deque()


def drain_front(deque):
    """从前端一个个取出，返回取出的顺序（也就是从前到后的内容）。"""
    out = []
    while not deque.isEmpty():
        out.append(deque.removeFront())
    return out


# ---------- 初始状态 ----------
def test_new_deque_is_empty(deque):
    """新建的双端队列为空，大小为 0。"""
    assert deque.isEmpty() is True
    assert deque.size() == 0


# ---------- addFront / addRear ----------
def test_add_front_makes_non_empty(deque):
    """addFront 一个元素后不再为空，大小为 1。"""
    deque.addFront("a")
    assert deque.isEmpty() is False
    assert deque.size() == 1


def test_add_rear_makes_non_empty(deque):
    """addRear 一个元素后不再为空，大小为 1。"""
    deque.addRear("a")
    assert deque.isEmpty() is False
    assert deque.size() == 1


def test_add_returns_none(deque):
    """addFront、addRear 只改状态，不返回值。"""
    assert deque.addFront(1) is None
    assert deque.addRear(2) is None


def test_add_front_order(deque):
    """连续 addFront 1、2、3，从前到后是 3、2、1。"""
    for i in [1, 2, 3]:
        deque.addFront(i)
    assert drain_front(deque) == [3, 2, 1]


def test_add_rear_order(deque):
    """连续 addRear 1、2、3，从前到后是 1、2、3。"""
    for i in [1, 2, 3]:
        deque.addRear(i)
    assert drain_front(deque) == [1, 2, 3]


def test_mixed_adds(deque):
    """两端混着加，前端加的在前面，后端加的在后面。"""
    deque.addRear(2)
    deque.addFront(1)
    deque.addRear(3)
    deque.addFront(0)
    assert drain_front(deque) == [0, 1, 2, 3]


@pytest.mark.parametrize("item", [None, 0, "", False, [], {"k": "v"}])
def test_accepts_any_value(deque, item):
    """None、0、空字符串这类假值和容器都能放进去，取出时原样拿回。"""
    deque.addFront(item)
    assert deque.size() == 1
    assert deque.removeRear() == item


# ---------- removeFront ----------
def test_remove_front_returns_front(deque):
    """removeFront 返回最前面的元素，并把它移除。"""
    for i in [1, 2, 3]:
        deque.addRear(i)
    assert deque.removeFront() == 1
    assert deque.size() == 2


def test_remove_front_single_element(deque):
    """只有一个元素时，removeFront 拿到它，队列变空。"""
    deque.addRear("only")
    assert deque.removeFront() == "only"
    assert deque.isEmpty() is True


def test_remove_front_empty_raises(deque):
    """空双端队列 removeFront 抛 IndexError。"""
    with pytest.raises(IndexError):
        deque.removeFront()


# ---------- removeRear ----------
def test_remove_rear_returns_rear(deque):
    """removeRear 返回最后面的元素，并把它移除。"""
    for i in [1, 2, 3]:
        deque.addRear(i)
    assert deque.removeRear() == 3
    assert deque.size() == 2


def test_remove_rear_single_element(deque):
    """只有一个元素时，removeRear 拿到它，队列变空。"""
    deque.addFront("only")
    assert deque.removeRear() == "only"
    assert deque.isEmpty() is True


def test_remove_rear_empty_raises(deque):
    """空双端队列 removeRear 抛 IndexError。"""
    with pytest.raises(IndexError):
        deque.removeRear()


def test_remove_after_emptied_raises(deque):
    """元素都取完以后，两端再取都抛 IndexError。"""
    deque.addFront(1)
    deque.removeRear()
    with pytest.raises(IndexError):
        deque.removeFront()
    with pytest.raises(IndexError):
        deque.removeRear()


# ---------- 当栈、当队列用 ----------
def test_same_end_is_lifo(deque):
    """同一端进、同一端出，是后进先出（像栈）。"""
    for i in range(4):
        deque.addRear(i)
    assert [deque.removeRear() for _ in range(4)] == [3, 2, 1, 0]


def test_opposite_ends_is_fifo(deque):
    """一端进、另一端出，是先进先出（像队列）。"""
    for i in range(4):
        deque.addRear(i)
    assert [deque.removeFront() for _ in range(4)] == [0, 1, 2, 3]


def test_palindrome_check(deque):
    """书上的回文检查：两端各取一个比较，"radar" 每次都相等。"""
    for ch in "radar":
        deque.addRear(ch)
    while deque.size() > 1:
        assert deque.removeFront() == deque.removeRear()
    assert deque.size() == 1


# ---------- 实例隔离 ----------
def test_instances_are_independent(deque):
    """不同 Deque 实例之间互不影响。"""
    other = Deque()
    deque.addFront(1)
    assert other.isEmpty() is True
