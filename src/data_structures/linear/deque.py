"""双端队列 Deque：两端都能添加和移除元素的有序集合。

和栈、队列不同，双端队列不限制从哪一端进出：前端、后端都能加，也都能删。
只用一端就是栈，一端进另一端出就是队列，所以它兼有两者的能力，
就像一列两头都能上下车的火车。

抽象数据类型（ADT）定义的操作：

- ``Deque()``：创建一个空双端队列
- ``addFront(item)``：在前端添加元素，不返回值
- ``addRear(item)``：在后端添加元素，不返回值
- ``removeFront()``：移除并返回前端元素
- ``removeRear()``：移除并返回后端元素
- ``isEmpty()``：双端队列是否为空，返回布尔值
- ``size()``：元素个数，返回整数

常见用途：回文检查、滑动窗口最大值、撤销与重做、任务窃取调度。

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》3.16 The Deque Abstract Data Type
  https://runestone.academy/ns/books/published/pythonds/BasicDS/TheDequeAbstractDataType.html
- 《Python数据结构与算法分析》3.17 Implementing a Deque in Python
  https://runestone.academy/ns/books/published/pythonds/BasicDS/ImplementingaDequeinPython.html
- 《Hello 算法》5.3 双向队列
  https://www.hello-algo.com/chapter_stack_and_queue/deque/
"""


class Deque:
    """双端队列：前端和后端都能添加、移除元素。"""

    def __init__(self):
        """创建一个空双端队列。"""
        self.items = []

    def addFront(self, item):
        """在前端添加一个元素，不返回任何值。

        :param item: 要添加的元素
        """
        self.items.insert(0, item)

    def addRear(self, item):
        """在后端添加一个元素，不返回任何值。

        :param item: 要添加的元素
        """
        self.items.append(item)

    def removeFront(self):
        """从前端移除一个元素并返回它。

        :return: 被移除的前端元素
        :raises IndexError: 双端队列为空时
        """
        return self.items.pop(0)

    def removeRear(self):
        """从后端移除一个元素并返回它。

        :return: 被移除的后端元素
        :raises IndexError: 双端队列为空时
        """
        return self.items.pop()

    def isEmpty(self):
        """检查双端队列是否为空。

        :return: 布尔值，为空返回 True，否则返回 False
        """
        return len(self.items) == 0

    def size(self):
        """返回双端队列中元素的数目。

        :return: 整数，元素个数
        """
        return len(self.items)
