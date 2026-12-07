"""有序列表 OrderedList：元素始终按从小到大的顺序排列的集合。

添加元素时不指定位置，由列表自己把它放到正确的位置上，
所以没有 ``append`` 和 ``insert``。
就像按身高排队，新来的人自己找到合适的位置插进去。

书上用链表实现，节点直接复用 ``unordered_list.Node``，不用再写一个节点类。

抽象数据类型（ADT）定义的操作：

- ``OrderedList()``：创建一个空有序列表
- ``add(item)``：按顺序放入元素，不返回值
- ``remove(item)``：删除元素，不返回值
- ``search(item)``：是否包含元素，返回布尔值
- ``index(item)``：元素的下标，返回整数
- ``pop()`` / ``pop(pos)``：移除并返回最后一个 / 指定下标的元素
- ``isEmpty()``：列表是否为空，返回布尔值
- ``size()``：元素个数，返回整数

因为有序，``search`` 遇到比目标大的元素就可以提前停止。

常见用途：维护排行榜、按优先级排列的任务、合并有序数据。
"""

from data_structures.comparable import Comparable


class OrderedList[T: Comparable]:
    """有序列表：元素按从小到大排列，添加时自动放到正确位置。

    T 是元素类型，上界是 Comparable：元素之间要能用 ``<`` 比较大小，
    比如 OrderedList[int]。
    """

    def __init__(self) -> None:
        """创建一个空有序列表。"""

    def add(self, item: T) -> None:
        """把元素放到保持有序的位置上，不返回任何值。

        :param item: 要添加的元素
        """

    def remove(self, item: T) -> None:
        """删除第一个等于 item 的元素，不返回任何值。

        :param item: 要删除的元素
        :raises ValueError: 列表中没有 item 时
        """

    def search(self, item: T) -> bool:
        """检查列表中是否有等于 item 的元素。

        :param item: 要查找的元素
        :return: 布尔值，找到返回 True，否则返回 False
        """

    def index(self, item: T) -> int:
        """返回第一个等于 item 的元素的下标。

        :param item: 要查找的元素
        :return: 整数，下标从 0 开始
        :raises ValueError: 列表中没有 item 时
        """

    def pop(self, pos: int | None = None) -> T:
        """移除并返回指定下标的元素，不传 pos 时移除最后一个。

        :param pos: 要移除的元素下标，默认 None 表示最后一个
        :return: 被移除的元素
        :raises IndexError: 列表为空或下标越界时
        """

    def isEmpty(self) -> bool:
        """检查列表是否为空。

        :return: 布尔值，为空返回 True，否则返回 False
        """

    def size(self) -> int:
        """返回列表中元素的数目。

        :return: 整数，元素个数
        """
