"""Queue 的单元测试：覆盖初始状态、enqueue / dequeue、FIFO 顺序和实例隔离。"""

import pytest

from data_structures.linear.queue import Queue


@pytest.fixture
def queue():
    """每个测试拿到一个全新的空队列，避免测试之间互相污染。"""
    return Queue()


# ---------- 初始状态 ----------
def test_new_queue_is_empty(queue):
    """新建的队列为空，大小为 0。"""
    assert queue.isEmpty() is True
    assert queue.size() == 0


# ---------- enqueue ----------
def test_enqueue_makes_queue_non_empty(queue):
    """入队一个元素后，队列不再为空，大小为 1。"""
    queue.enqueue("a")
    assert queue.isEmpty() is False
    assert queue.size() == 1


def test_enqueue_returns_none(queue):
    """enqueue 只改状态，不返回值。"""
    assert queue.enqueue(1) is None


def test_enqueue_increases_size(queue):
    """每入队一个，大小加 1。"""
    for i in range(1, 6):
        queue.enqueue(i)
        assert queue.size() == i


@pytest.mark.parametrize("item", [None, 0, "", False, [], {"k": "v"}])
def test_enqueue_accepts_any_value(queue, item):
    """None、0、空字符串这类假值和容器都能入队，出队时原样取回。"""
    queue.enqueue(item)
    assert queue.size() == 1
    assert queue.isEmpty() is False
    assert queue.dequeue() == item


# ---------- dequeue ----------
def test_dequeue_single_element(queue):
    """只有一个元素时，出队拿到它，队列变空。"""
    queue.enqueue("only")
    assert queue.dequeue() == "only"
    assert queue.isEmpty() is True
    assert queue.size() == 0


def test_dequeue_returns_front(queue):
    """dequeue 返回最先入队的元素，并把它移除。"""
    queue.enqueue(1)
    queue.enqueue(2)
    queue.enqueue(3)
    assert queue.dequeue() == 1
    assert queue.size() == 2


def test_dequeue_empty_raises(queue):
    """空队列 dequeue 抛 IndexError。"""
    with pytest.raises(IndexError):
        queue.dequeue()


def test_dequeue_after_emptied_raises(queue):
    """元素都出队以后再 dequeue，也抛 IndexError。"""
    queue.enqueue(1)
    queue.dequeue()
    with pytest.raises(IndexError):
        queue.dequeue()


# ---------- FIFO 顺序 ----------
def test_fifo_order(queue):
    """依次入队 0~4，逐个出队，顺序还是 0~4（先进先出）。"""
    for i in range(5):
        queue.enqueue(i)
    out = []
    while not queue.isEmpty():
        out.append(queue.dequeue())
    assert out == [0, 1, 2, 3, 4]


def test_interleaved_enqueue_dequeue(queue):
    """入队、出队交替进行，顺序仍然先进先出。"""
    queue.enqueue("a")
    queue.enqueue("b")
    assert queue.dequeue() == "a"
    queue.enqueue("c")
    assert queue.dequeue() == "b"
    assert queue.dequeue() == "c"
    assert queue.isEmpty() is True


def test_falsy_values_keep_order(queue):
    """全是假值时顺序也不乱，不会把 None、0、空字符串混在一起。"""
    for item in [None, 0, "", False]:
        queue.enqueue(item)
    assert [queue.dequeue() for _ in range(4)] == [None, 0, "", False]


# ---------- 实例隔离 ----------
def test_instances_are_independent(queue):
    """不同 Queue 实例之间互不影响。"""
    other = Queue()
    queue.enqueue(1)
    assert other.isEmpty() is True
    assert other.size() == 0
