"""二叉堆 BinaryHeap：用完全二叉树实现的优先队列。

堆是一棵完全二叉树（除最后一层外都是满的，最后一层从左往右排），
并满足堆的有序性：每个节点都不大于它的子节点，所以根就是最小值（最小堆）。
因为是完全二叉树，可以直接存在列表里：下标 p 的子节点在 2p 和 2p+1。
就像医院急诊，不按来的先后，而是谁最紧急谁先看。

抽象数据类型定义的操作：

- ``BinaryHeap()``：创建一个空二叉堆
- ``insert(k)``：加入一个元素，不返回值
- ``findMin()``：返回最小的元素，不移除
- ``delMin()``：移除并返回最小的元素
- ``isEmpty()``：堆是否为空，返回布尔值
- ``size()``：元素个数，返回整数
- ``buildHeap(alist)``：用一个列表一次性建堆，不返回值

insert / delMin 是 O(log n)，findMin 是 O(1)，buildHeap 是 O(n)。

常见用途：优先队列、堆排序、Top K、Dijkstra 最短路径、合并 K 个有序列表。
"""

from data_structures.comparable import Comparable


class BinaryHeap[T: Comparable]:
    """最小二叉堆：根是最小的元素。

    T 是元素类型，上界是 Comparable：元素之间要能用 ``<`` 比较大小，
    比如 BinaryHeap[int]。
    """

    def __init__(self) -> None:
        """创建一个空二叉堆。"""

    def insert(self, k: T) -> None:
        """加入一个元素，并保持堆的有序性，不返回任何值。

        :param k: 要加入的元素
        """

    def findMin(self) -> T:
        """返回最小的元素，但不移除。

        :return: 最小的元素
        :raises IndexError: 堆为空时
        """

    def delMin(self) -> T:
        """移除并返回最小的元素，并保持堆的有序性。

        :return: 被移除的最小元素
        :raises IndexError: 堆为空时
        """

    def isEmpty(self) -> bool:
        """检查堆是否为空。

        :return: 布尔值，为空返回 True，否则返回 False
        """

    def size(self) -> int:
        """返回堆中元素的数目。

        :return: 整数，元素个数
        """

    def buildHeap(self, alist: list[T]) -> None:
        """用一个列表的全部元素重新建堆，原有内容会被替换，不返回任何值。

        :param alist: 用来建堆的元素
        """
