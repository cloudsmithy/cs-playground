"""无序列表 UnorderedList：用链表实现的、元素没有大小顺序的列表。

链表由节点（Node）串起来，每个节点存一个值和一个指向下一个节点的引用，
最后一个节点的引用是 None。列表只需要记住第一个节点（head），
从它出发就能一个一个走到所有节点。就像寻宝游戏里，
每张纸条都写着下一张纸条藏在哪。

和 Python 列表（连续数组）相比：

- 在头部添加是 O(1)，不用整体挪动元素
- 按下标访问、在末尾添加要从头走过去，O(n)；Python 列表是 O(1)
- 每个节点要多存一个引用，更占内存

抽象数据类型（ADT）定义的操作：

- ``UnorderedList()``：创建一个空列表
- ``add(item)``：在头部添加元素，不返回值
- ``append(item)``：在末尾添加元素，不返回值
- ``insert(pos, item)``：在下标 pos 处插入元素，不返回值
- ``remove(item)``：删除第一个等于 item 的元素，不返回值
- ``search(item)``：是否包含元素，返回布尔值
- ``index(item)``：元素的下标，返回整数
- ``pop()`` / ``pop(pos)``：移除并返回最后一个 / 指定下标的元素
- ``isEmpty()``：列表是否为空，返回布尔值
- ``size()``：元素个数，返回整数

常见用途：实现栈和队列、LRU 缓存（配合哈希表）、多项式表示、
需要频繁在头部插入删除的场景。

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》3.20 The Unordered List Abstract Data Type
  https://runestone.academy/ns/books/published/pythonds/BasicDS/TheUnorderedListAbstractDataType.html
- 《Python数据结构与算法分析》3.21 Implementing an Unordered List: Linked Lists
  https://runestone.academy/ns/books/published/pythonds/BasicDS/ImplementinganUnorderedListLinkedLists.html
- 《Hello 算法》4.2 链表
  https://www.hello-algo.com/chapter_array_and_linkedlist/linked_list/
"""


class Node:
    """链表节点：存一个值，以及指向下一个节点的引用。"""

    def __init__(self, initdata):
        """创建一个节点，下一个节点为 None。

        :param initdata: 节点存的值
        """
        self.data = initdata
        self.next = None

    def getData(self):
        """返回节点存的值。

        :return: 节点的值
        """
        return self.data

    def getNext(self):
        """返回下一个节点。

        :return: 下一个节点，没有返回 None
        """
        return self.next

    def setData(self, newdata):
        """修改节点存的值，不返回任何值。

        :param newdata: 新的值
        """
        self.data = newdata

    def setNext(self, newnext):
        """修改指向下一个节点的引用，不返回任何值。

        :param newnext: 新的下一个节点，None 表示这是最后一个
        """
        self.next = newnext


class UnorderedList:
    """无序列表：用链表把节点串起来，只记住头节点。"""

    def __init__(self):
        """创建一个空列表，头节点为 None。"""
        self.head = None

    def add(self, item):
        """在列表头部添加一个元素，不返回任何值。

        :param item: 要添加的元素
        """
        new_node = Node(item)
        new_node.next = self.head
        self.head = new_node

    def append(self, item):
        """在列表末尾添加一个元素，不返回任何值。

        :param item: 要添加的元素
        """
        new_node = Node(item)
        current = self.head
        if current is None:
            self.head = new_node
            return
        while current.next is not None:
            current = current.next
        current.next = new_node

    def insert(self, pos, item):
        """在下标 pos 处插入一个元素，原来 pos 及之后的元素往后移，不返回任何值。

        :param pos: 插入的位置，从 0 开始
        :param item: 要插入的元素
        :raises IndexError: pos 越界时
        """
        if pos < 0:
            raise IndexError("insert index out of range")

        new_node = Node(item)
        if pos == 0:
            new_node.next = self.head
            self.head = new_node
            return

        cnt = 0
        current = self.head

        while current is not None:
            if cnt == pos - 1:
                new_node.next = current.next
                current.next = new_node
                return
            cnt += 1
            current = current.next
        raise IndexError("insert index out of range")  # 3

    def remove(self, item):
        """删除第一个等于 item 的元素，不返回任何值。

        :param item: 要删除的元素
        :raises ValueError: 列表中没有 item 时
        """
        if self.head is None:
            raise ValueError(f"{item!r} is not in list")

        if self.head.data == item:
            self.head = self.head.next
            return

        pre = self.head
        current = self.head.next
        while current is not None:
            if current.data == item:
                pre.next = current.next
                return
            pre, current = current, current.next
        raise ValueError(f"{item!r} is not in list")

    def search(self, item):
        """检查列表中是否有等于 item 的元素。

        :param item: 要查找的元素
        :return: 布尔值，找到返回 True，否则返回 False
        """
        current = self.head
        while current is not None:
            if current.data == item:
                return True
            current = current.next
        return False

    def index(self, item):
        """返回第一个等于 item 的元素的下标。

        :param item: 要查找的元素
        :return: 整数，下标从 0 开始
        :raises ValueError: 列表中没有 item 时
        """
        current = self.head
        cnt = 0
        while current is not None:
            if current.data == item:
                return cnt
            cnt += 1
            current = current.next
        # 空列表时循环一次都不执行，也会走到这里，所以不用单独判断
        raise ValueError(f"{item!r} is not in list")

    def pop(self, pos=None):
        """移除并返回指定下标的元素，不传 pos 时移除最后一个。

        :param pos: 要移除的元素下标，默认 None 表示最后一个
        :return: 被移除的元素
        :raises IndexError: 列表为空或下标越界时
        """

    def isEmpty(self):
        return self.head is None

    def size(self):
        """返回列表中元素的数目。

        :return: 整数，元素个数
        """
        current = self.head
        count = 0
        while current is not None:
            count += 1
            current = current.next
        return count
