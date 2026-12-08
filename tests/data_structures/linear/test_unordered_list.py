"""无序列表 UnorderedList 的单元测试。"""

import re

import pytest

from data_structures.linear.unordered_list import Node, UnorderedList


def make(*items):
    """按顺序 append，造一个内容为 items 的列表。"""
    ulist = UnorderedList()
    for item in items:
        ulist.append(item)
    return ulist


def to_list(ulist):
    """从头节点一路往后走，把内容按顺序收集成 Python 列表，方便断言。"""
    result = []
    current = ulist.head
    while current is not None:
        result.append(current.getData())
        current = current.getNext()
    return result


# ---------- remove：删除位置 ----------
def test_remove_head():
    """删除头节点，头往后挪一个。"""
    ulist = make(1, 2, 3)
    ulist.remove(1)
    assert to_list(ulist) == [2, 3]
    assert ulist.size() == 2


def test_remove_middle():
    """删除中间节点，前一个节点直接连到后一个。"""
    ulist = make(1, 2, 3)
    ulist.remove(2)
    assert to_list(ulist) == [1, 3]
    assert ulist.size() == 2


def test_remove_tail():
    """删除尾节点后，原来的倒数第二个变成尾，还能继续 append。"""
    ulist = make(1, 2, 3)
    ulist.remove(3)
    assert to_list(ulist) == [1, 2]
    ulist.append(4)
    assert to_list(ulist) == [1, 2, 4]


def test_remove_only_element():
    """删除唯一的元素后变回空列表，之后还能正常添加。"""
    ulist = make("a")
    ulist.remove("a")
    assert ulist.isEmpty()
    assert ulist.size() == 0
    ulist.append("b")
    assert to_list(ulist) == ["b"]


def test_remove_all_one_by_one():
    """按任意顺序把元素全部删掉，最后是空列表。"""
    ulist = make(1, 2, 3)
    for item in (2, 3, 1):
        ulist.remove(item)
    assert ulist.isEmpty()
    assert to_list(ulist) == []


def test_remove_second_to_last():
    """删除倒数第二个，尾节点要接到前面。"""
    ulist = make(1, 2, 3, 4)
    ulist.remove(3)
    assert to_list(ulist) == [1, 2, 4]


@pytest.mark.parametrize("index", range(5))
def test_remove_every_position(index):
    """5 个元素的列表，每个位置都删一次，剩下的顺序不变。"""
    items = ["a", "b", "c", "d", "e"]
    ulist = make(*items)
    ulist.remove(items[index])
    assert to_list(ulist) == items[:index] + items[index + 1 :]


def test_remove_head_then_add():
    """删掉头节点后再 add，新元素接在新的头前面。"""
    ulist = make(1, 2)
    ulist.remove(1)
    ulist.add(0)
    assert to_list(ulist) == [0, 2]


def test_remove_from_list_built_by_add():
    """用 add 头插出来的列表顺序是反的，删头删尾都要对。"""
    ulist = UnorderedList()
    for item in (1, 2, 3):
        ulist.add(item)
    assert to_list(ulist) == [3, 2, 1]
    ulist.remove(1)
    assert to_list(ulist) == [3, 2]
    ulist.remove(3)
    assert to_list(ulist) == [2]


def test_remove_from_long_list():
    """1000 个元素的长列表，删首、删尾、删中间都正常。"""
    ulist = make(*range(1000))
    ulist.remove(999)
    ulist.remove(0)
    ulist.remove(500)
    assert ulist.size() == 997
    expected = [i for i in range(1000) if i not in (0, 500, 999)]
    assert to_list(ulist) == expected


# ---------- remove：重复元素 ----------
def test_remove_only_first_occurrence():
    """有重复时只删第一个，后面的保留。"""
    ulist = make(1, 2, 1)
    ulist.remove(1)
    assert to_list(ulist) == [2, 1]


def test_remove_adjacent_duplicates():
    """相邻的重复元素，也只删第一个。"""
    ulist = make(2, 2, 3)
    ulist.remove(2)
    assert to_list(ulist) == [2, 3]


def test_remove_duplicates_at_tail():
    """重复元素在末尾时，删的是前一个，尾节点保留。"""
    ulist = make(1, 2, 2)
    ulist.remove(2)
    assert to_list(ulist) == [1, 2]


def test_remove_all_same_values():
    """全是同一个值，删一次少一个，删光以后再删就报错。"""
    ulist = make(7, 7, 7)
    for left in (2, 1, 0):
        ulist.remove(7)
        assert ulist.size() == left
    with pytest.raises(ValueError):
        ulist.remove(7)


# ---------- remove：找不到 ----------
def test_remove_missing_raises_and_keeps_list():
    """找不到时抛 ValueError，信息和 list.remove 的格式一样，列表内容不变。"""
    ulist = make(1, 2, 3)
    with pytest.raises(ValueError, match="9 is not in list"):
        ulist.remove(9)
    assert to_list(ulist) == [1, 2, 3]


def test_remove_from_empty_raises():
    """空列表上 remove 抛 ValueError。"""
    ulist = make()
    with pytest.raises(ValueError, match="1 is not in list"):
        ulist.remove(1)


def test_remove_missing_message_uses_repr():
    """报错信息用 repr 显示元素，字符串带引号。"""
    ulist = make("a")
    with pytest.raises(ValueError, match="'dog' is not in list"):
        ulist.remove("dog")


def test_remove_same_item_twice_raises():
    """只出现一次的元素，删第二次就找不到了。"""
    ulist = make(1, 2, 3)
    ulist.remove(2)
    with pytest.raises(ValueError, match="2 is not in list"):
        ulist.remove(2)
    assert to_list(ulist) == [1, 3]


def test_remove_after_emptied_raises():
    """全部删光后，再删任何元素都抛 ValueError。"""
    ulist = make(1)
    ulist.remove(1)
    with pytest.raises(ValueError):
        ulist.remove(1)


def test_remove_missing_keeps_size():
    """删除失败不影响大小。"""
    ulist = make(1, 2, 3)
    with pytest.raises(ValueError):
        ulist.remove(4)
    assert ulist.size() == 3


def test_remove_missing_none_message():
    """删不存在的 None，信息是 None is not in list。"""
    ulist = make(1)
    with pytest.raises(ValueError, match="None is not in list"):
        ulist.remove(None)


def test_remove_missing_message_keeps_spaces():
    """repr 会保留字符串首尾的空格，报错信息里能看出来。"""
    ulist = make("dog")
    with pytest.raises(ValueError, match=re.escape("'dog ' is not in list")):
        ulist.remove("dog ")


# ---------- remove：假值元素 ----------
# 假值容易被 `if current.data:` 这类写法误判，单独覆盖
@pytest.mark.parametrize("item", [None, 0, "", []])
def test_remove_falsy_item(item):
    """None、0、空字符串、空列表这类假值也能按值删除。"""
    ulist = make(1, item, 2)
    ulist.remove(item)
    assert to_list(ulist) == [1, 2]


def test_remove_distinguishes_falsy_values():
    """删 None 不会误删 0：按 == 比较，不按真假比较。"""
    ulist = make(0, None)
    ulist.remove(None)
    assert to_list(ulist) == [0]


# ---------- remove：按值比较 ----------
def test_remove_equal_but_not_same_object():
    """按 == 比较，不要求是同一个对象：新建的 [1, 2] 也能删掉原来的 [1, 2]。"""
    ulist = make([1, 2], [3])
    ulist.remove([1, 2])
    assert to_list(ulist) == [[3]]


def test_remove_int_by_equal_float():
    """1 == 1.0，所以 remove(1.0) 会删掉 1，和 list.remove 一样。"""
    ulist = make(1, 2)
    ulist.remove(1.0)
    assert to_list(ulist) == [2]


# ---------- remove：和其他操作配合 ----------
def test_remove_updates_size_search_index():
    """删除后 size 减一，search 找不到被删的元素，后面元素的下标前移一位。"""
    ulist = make("a", "b", "c")
    ulist.remove("b")
    assert ulist.size() == 2
    assert not ulist.search("b")
    assert ulist.index("c") == 1


# ---------- remove：和 list.remove 行为一致 ----------
@pytest.mark.parametrize(
    ("items", "target"),
    [
        ([1, 2, 3], 2),
        ([3, 1, 3, 1], 1),
        (["x"], "x"),
        ([0, False, None], None),
        ([1, 2, 3], 4),
        ([], 1),
    ],
)
def test_remove_matches_builtin_list(items, target):
    """同样的数据和目标，删除结果（或者是否抛 ValueError）和 Python 内置 list 一致。"""
    ulist = make(*items)
    expected = list(items)
    try:
        expected.remove(target)
    except ValueError:
        with pytest.raises(ValueError):
            ulist.remove(target)
    else:
        ulist.remove(target)
    assert to_list(ulist) == expected


# ---------- Node ----------
def test_node_new_has_no_next():
    """新建的节点存着值，下一个节点是 None。"""
    node = Node("a")
    assert node.getData() == "a"
    assert node.getNext() is None


def test_node_set_data():
    """setData 改节点的值，不返回值。"""
    node = Node(1)
    assert node.setData(2) is None
    assert node.getData() == 2


def test_node_set_next():
    """setNext 把两个节点连起来，设成 None 又断开。"""
    first, second = Node(1), Node(2)
    assert first.setNext(second) is None
    assert first.getNext() is second
    first.setNext(None)
    assert first.getNext() is None


@pytest.mark.parametrize("value", [None, 0, ""])
def test_node_falsy_data(value):
    """节点可以存 None、0、空字符串这类假值。"""
    assert Node(value).getData() == value


# ---------- isEmpty / size ----------
def test_new_list_is_empty():
    """新建的列表为空，大小为 0，头节点是 None。"""
    ulist = UnorderedList()
    assert ulist.isEmpty() is True
    assert ulist.size() == 0
    assert ulist.head is None


def test_not_empty_after_add():
    """加一个元素后不再为空，大小为 1。"""
    ulist = UnorderedList()
    ulist.add(1)
    assert ulist.isEmpty() is False
    assert ulist.size() == 1


def test_size_counts_all_nodes():
    """size 数出所有节点。"""
    assert make(*range(10)).size() == 10


def test_falsy_items_are_counted():
    """存的是假值也算元素，列表不为空。"""
    ulist = make(None, 0, "")
    assert ulist.isEmpty() is False
    assert ulist.size() == 3


def test_empty_again_after_removing_all():
    """全部删掉以后又变回空列表。"""
    ulist = make(1, 2)
    ulist.remove(1)
    ulist.remove(2)
    assert ulist.isEmpty() is True
    assert ulist.size() == 0


# ---------- add ----------
def test_add_returns_none():
    """add 只改状态，不返回值。"""
    assert UnorderedList().add(1) is None


def test_add_puts_item_at_head():
    """add 加在头部，新加的成为头节点。"""
    ulist = UnorderedList()
    ulist.add(1)
    ulist.add(2)
    assert ulist.head.getData() == 2


def test_add_order_is_reversed():
    """依次 add 1、2、3，从头往后是 3、2、1（书上的例子）。"""
    ulist = UnorderedList()
    for item in [1, 2, 3]:
        ulist.add(item)
    assert to_list(ulist) == [3, 2, 1]


@pytest.mark.parametrize("item", [None, 0, "", [], {"k": "v"}])
def test_add_accepts_any_value(item):
    """None、0、空字符串和容器都能加进去。"""
    ulist = UnorderedList()
    ulist.add(item)
    assert to_list(ulist) == [item]


# ---------- append ----------
def test_append_returns_none():
    """append 只改状态，不返回值。"""
    assert UnorderedList().append(1) is None


def test_append_to_empty_sets_head():
    """空列表 append，新节点就是头节点。"""
    ulist = UnorderedList()
    ulist.append("a")
    assert ulist.head.getData() == "a"
    assert ulist.head.getNext() is None


def test_append_keeps_order():
    """依次 append 1、2、3，从头往后还是 1、2、3。"""
    ulist = UnorderedList()
    for item in [1, 2, 3]:
        ulist.append(item)
    assert to_list(ulist) == [1, 2, 3]


def test_append_after_add():
    """先 add 再 append，append 的在最后。"""
    ulist = UnorderedList()
    ulist.add(2)
    ulist.add(1)
    ulist.append(3)
    assert to_list(ulist) == [1, 2, 3]


def test_append_falsy_values():
    """append 假值，顺序不乱。"""
    assert to_list(make(None, 0, "", False)) == [None, 0, "", False]


# ---------- insert ----------
def test_insert_returns_none():
    """insert 只改状态，不返回值。"""
    assert UnorderedList().insert(0, "a") is None


def test_insert_into_empty():
    """空列表在下标 0 插入，就是唯一的元素。"""
    ulist = UnorderedList()
    ulist.insert(0, "a")
    assert to_list(ulist) == ["a"]


def test_insert_at_head():
    """下标 0 插入，成为新的头节点。"""
    ulist = make(1, 2, 3)
    ulist.insert(0, 0)
    assert to_list(ulist) == [0, 1, 2, 3]


def test_insert_in_middle():
    """中间插入，原来这个位置及之后的往后挪。"""
    ulist = make(1, 2, 4)
    ulist.insert(2, 3)
    assert to_list(ulist) == [1, 2, 3, 4]


def test_insert_at_end():
    """下标等于 size，插在最后，和 append 一样。"""
    ulist = make(1, 2)
    ulist.insert(2, 3)
    assert to_list(ulist) == [1, 2, 3]
    assert ulist.size() == 3


@pytest.mark.parametrize("pos", [0, 1, 2, 3, 4])
def test_insert_every_position_matches_list(pos):
    """每个合法位置插入的结果，都和内置 list.insert 一样。"""
    items = ["a", "b", "c", "d"]
    ulist = make(*items)
    ulist.insert(pos, "x")
    expected = list(items)
    expected.insert(pos, "x")
    assert to_list(ulist) == expected


def test_insert_falsy_value():
    """插入假值也能放到正确位置。"""
    ulist = make(1, 2)
    ulist.insert(1, None)
    assert to_list(ulist) == [1, None, 2]


@pytest.mark.parametrize(("items", "pos"), [((), 1), ((1, 2), 3), ((1, 2), 10)])
def test_insert_past_end_raises(items, pos):
    """下标比 size 还大，抛 IndexError，列表不变。"""
    ulist = make(*items)
    with pytest.raises(IndexError):
        ulist.insert(pos, "x")
    assert to_list(ulist) == list(items)


def test_insert_negative_raises():
    """下标是负数，抛 IndexError，列表不变。"""
    ulist = make(1, 2)
    with pytest.raises(IndexError):
        ulist.insert(-1, "x")
    assert to_list(ulist) == [1, 2]


# ---------- search ----------
def test_search_empty():
    """空列表里什么都找不到。"""
    assert UnorderedList().search(1) is False


@pytest.mark.parametrize("item", [1, 2, 3])
def test_search_found_at_head_middle_tail(item):
    """在头、中间、尾都能找到。"""
    assert make(1, 2, 3).search(item) is True


def test_search_missing():
    """不在列表里返回 False。"""
    assert make(1, 2, 3).search(4) is False


@pytest.mark.parametrize("item", [None, 0, ""])
def test_search_falsy_items(item):
    """None、0、空字符串这类假值也能找到。"""
    assert make("a", None, 0, "").search(item) is True


def test_search_none_not_confused_with_falsy():
    """列表里没有 None 时，找 None 返回 False。"""
    assert make(0, "", False).search(None) is False


def test_search_does_not_change_list():
    """查找不修改列表。"""
    ulist = make(1, 2, 3)
    ulist.search(2)
    assert to_list(ulist) == [1, 2, 3]


# ---------- index ----------
@pytest.mark.parametrize(("item", "expected"), [("a", 0), ("b", 1), ("c", 2)])
def test_index_positions(item, expected):
    """头、中间、尾的下标分别是 0、1、2。"""
    assert make("a", "b", "c").index(item) == expected


def test_index_first_occurrence():
    """有重复时返回第一个的下标，和 list.index 一样。"""
    assert make(1, 2, 1, 2).index(2) == 1


def test_index_falsy_item():
    """假值也能找到正确的下标。"""
    assert make("a", 0, None, "").index(None) == 2


def test_index_missing_raises():
    """不在列表里抛 ValueError。"""
    with pytest.raises(ValueError, match=re.escape("4 is not in list")):
        make(1, 2, 3).index(4)


def test_index_empty_raises():
    """空列表 index 也抛 ValueError。"""
    with pytest.raises(ValueError):
        UnorderedList().index(1)


def test_index_message_uses_repr():
    """报错信息里的元素用 repr，字符串带引号，和 list.index 一样。"""
    with pytest.raises(ValueError, match=re.escape("'x' is not in list")):
        make("a").index("x")


@pytest.mark.parametrize(
    ("items", "target"),
    [([1, 2, 3], 3), ([3, 1, 3], 3), ([0, False, None], None), ([1, 2], 5)],
)
def test_index_matches_builtin_list(items, target):
    """结果（或是否抛 ValueError）和内置 list.index 一致。"""
    ulist = make(*items)
    try:
        expected = items.index(target)
    except ValueError:
        with pytest.raises(ValueError):
            ulist.index(target)
    else:
        assert ulist.index(target) == expected
