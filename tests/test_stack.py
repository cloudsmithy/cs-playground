"""Stack 的单元测试：覆盖初始状态、push / peek / pop、LIFO 顺序和实例隔离。"""

import pytest

from stack import Stack


@pytest.fixture
def stack():
    """每个测试拿到一个全新的空栈，避免测试之间互相污染。"""
    return Stack()


# ---------- 初始状态 ----------
def test_new_stack_is_empty(stack):
    """新建的栈应为空，大小为 0。"""
    assert stack.isEmpty()
    assert stack.size() == 0


# ---------- push ----------
def test_push_returns_items(stack):
    """push 返回入栈后的内部列表，元素按入栈顺序排列。"""
    assert stack.push(1) == [1]
    assert stack.push(2) == [1, 2]


def test_push_makes_stack_non_empty(stack):
    """push 一个元素后，栈不再为空，大小为 1。"""
    stack.push("a")
    assert not stack.isEmpty()
    assert stack.size() == 1


# 覆盖 None、各种“假值”和容器类型，确认栈不对元素类型做限制
@pytest.mark.parametrize("item", [None, 0, "", [], {"k": "v"}, (1, 2)])
def test_push_accepts_any_type(stack, item):
    """任意类型的元素都能入栈，且 peek 能原样取回。"""
    stack.push(item)
    assert stack.size() == 1
    assert stack.peek() == item


# ---------- peek ----------
def test_peek_returns_top_without_removing(stack):
    """peek 返回最后入栈的元素，且不改变栈的大小。"""
    stack.push(1)
    stack.push(2)
    assert stack.peek() == 2
    assert stack.size() == 2


def test_peek_empty_raises(stack):
    """对空栈 peek 抛出 IndexError。"""
    with pytest.raises(IndexError):
        stack.peek()


# ---------- pop ----------
def test_pop_removes_top_and_returns_remaining(stack):
    """pop 移除栈顶，返回剩余的内部列表（而不是被弹出的元素）。"""
    stack.push(1)
    stack.push(2)
    assert stack.pop() == [1]
    assert stack.peek() == 1
    assert stack.size() == 1


def test_pop_until_empty(stack):
    """弹出最后一个元素后，栈变回空栈。"""
    stack.push(1)
    stack.pop()
    assert stack.isEmpty()


def test_pop_empty_raises(stack):
    """对空栈 pop 抛出 IndexError。"""
    with pytest.raises(IndexError):
        stack.pop()


# ---------- LIFO 顺序 ----------
def test_lifo_order(stack):
    """依次压入 0~4，逐个取栈顶再弹出，顺序应为 4~0（后进先出）。"""
    for i in range(5):
        stack.push(i)
    popped = []
    while not stack.isEmpty():
        # pop 不返回被弹出的元素，所以先 peek 记录再 pop
        popped.append(stack.peek())
        stack.pop()
    assert popped == [4, 3, 2, 1, 0]


# ---------- 实例隔离 ----------
def test_instances_are_independent(stack):
    """items 是实例属性，不同 Stack 实例之间互不影响。"""
    other = Stack()
    stack.push(1)
    assert other.isEmpty()
