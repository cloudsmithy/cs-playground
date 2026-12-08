"""动态数组 ArrayList：容量不够时自动扩容的数组，也就是 Python list 的原理。

普通数组长度固定，申请时就要定好能放多少个；动态数组在装满时申请一块更大的
空间（比如 2 倍），把旧元素整体搬过去，所以用起来像是长度可变。
就像搬家：房子住满了就换一套大一倍的，把东西全部搬过去。

这个结构来自《Hello 算法》第 4 章「列表」一节（书上叫 MyList），
《Python数据结构与算法分析》没有单独实现它。方法名按本仓库的风格：

- ``ArrayList()``：创建一个空的动态数组，带一个初始容量
- ``size()``：元素个数，返回整数
- ``capacity()``：当前容量（底层数组能放多少个），返回整数
- ``get(index)``：返回下标 index 的元素
- ``set(index, item)``：把下标 index 的元素改成 item，不返回值
- ``append(item)``：在末尾添加元素，装满时先扩容，不返回值
- ``insert(index, item)``：在下标 index 处插入元素，后面的元素往后挪，不返回值
- ``pop(index)``：移除并返回下标 index 的元素，后面的元素往前挪
- ``isEmpty()``：是否为空，返回布尔值
- ``extendCapacity()``：扩容，不返回值
- ``toList()``：把有效元素复制成一个新的 Python 列表返回

和《Hello 算法》的对应：``add`` 叫 ``append``，``remove(index)`` 叫 ``pop(index)``，
``to_array`` 叫 ``toList``，参数顺序改成和 Python list 一样的 ``(index, item)``。

实现要求：底层用固定长度的 Python 列表模拟数组（比如 ``[None] * capacity``），
自己记录元素个数，不能直接靠 Python list 的 append 自动扩容。

常见用途：几乎所有需要「按下标快速访问、长度又会变」的场景，Python 的 list、
Java 的 ArrayList、C++ 的 vector 都是它。

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》没有单独讲；list 的性能分析看 2.6 Lists
  https://runestone.academy/ns/books/published/pythonds/AlgorithmAnalysis/Lists.html
- 《Hello 算法》4.1 数组
  https://www.hello-algo.com/chapter_array_and_linkedlist/array/
- 《Hello 算法》4.3 列表
  https://www.hello-algo.com/chapter_array_and_linkedlist/list/
"""


class ArrayList:
    """动态数组：底层是固定长度的数组，装满时自动扩容。"""

    def __init__(self):
        """创建一个空的动态数组。"""

    def size(self):
        """返回元素个数。

        :return: 整数，元素个数
        """

    def capacity(self):
        """返回当前容量，也就是底层数组的长度。

        :return: 整数，容量
        """

    def get(self, index):
        """返回下标 index 的元素。

        :param index: 下标，从 0 开始
        :return: 该位置的元素
        :raises IndexError: 下标越界时
        """

    def set(self, index, item):
        """把下标 index 的元素改成 item，不返回任何值。

        :param index: 下标，从 0 开始
        :param item: 新的元素
        :raises IndexError: 下标越界时
        """

    def append(self, item):
        """在末尾添加一个元素，装满时先扩容，不返回任何值。

        :param item: 要添加的元素
        """

    def insert(self, index, item):
        """在下标 index 处插入元素，原来 index 及之后的元素往后挪一位，不返回任何值。

        :param index: 插入的位置，0 到 size()（含，等于 size() 时就是 append）
        :param item: 要插入的元素
        :raises IndexError: 下标越界时
        """

    def pop(self, index=None):
        """移除并返回下标 index 的元素，后面的元素往前挪一位。

        不传 index 时移除最后一个。

        :param index: 要移除的下标，默认 None 表示最后一个
        :return: 被移除的元素
        :raises IndexError: 数组为空或下标越界时
        """

    def isEmpty(self):
        """检查是否为空。

        :return: 布尔值，为空返回 True，否则返回 False
        """

    def extendCapacity(self):
        """扩容：申请一个更大的底层数组，把现有元素搬过去，不返回任何值。"""

    def toList(self):
        """把有效元素按顺序复制成一个新的 Python 列表。

        :return: 新列表，修改它不影响本数组
        """
