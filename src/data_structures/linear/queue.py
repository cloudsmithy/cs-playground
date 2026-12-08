"""队列 Queue：先进先出（FIFO, First In First Out）的有序集合。

元素从一端（队尾）添加，从另一端（队头）移除，最先放进去的最先拿出来，
就像排队买东西，新来的排到队尾，队头的人先办完离开。

抽象数据类型（ADT）定义的操作：

- ``Queue()``：创建一个空队列
- ``enqueue(item)``：在队尾添加元素，不返回值
- ``dequeue()``：移除并返回队头元素
- ``isEmpty()``：队列是否为空，返回布尔值
- ``size()``：元素个数，返回整数

常见用途：任务调度、打印队列、广度优先搜索、消息队列、模拟排队。

拓展阅读：``docs/further-reading/data_structures/linear/queue.md``

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》3.11 The Queue Abstract Data Type
  https://runestone.academy/ns/books/published/pythonds/BasicDS/TheQueueAbstractDataType.html
- 《Python数据结构与算法分析》3.12 Implementing a Queue in Python
  https://runestone.academy/ns/books/published/pythonds/BasicDS/ImplementingaQueueinPython.html
- 《Hello 算法》5.2 队列
  https://www.hello-algo.com/chapter_stack_and_queue/queue/
"""


class Queue:
    """队列（先进先出，FIFO）：在队尾添加元素，从队头移除元素。

    实现方式按书上的写法：底层用 Python 列表，列表头部（下标 0）当队尾，
    列表末尾当队头。

    时间复杂度：

    - enqueue：O(n)，``insert(0, item)`` 要把已有元素整体往后挪一位
    - dequeue：O(1)，``pop()`` 从列表末尾取
    - isEmpty / size：O(1)
    """

    def __init__(self):
        """创建一个空队列。"""
        self.items = []

    def enqueue(self, item):
        """在队尾添加一个元素，不返回任何值。

        :param item: 要入队的元素
        """
        self.items.insert(0, item)

    def dequeue(self):
        """从队头移除一个元素并返回它，会修改队列的内容。

        :return: 被移除的队头元素
        :raises IndexError: 队列为空时
        """
        return self.items.pop()

    def isEmpty(self):
        """检查队列是否为空。

        :return: 布尔值，为空返回 True，否则返回 False
        """
        return not self.items

    def size(self):
        """返回队列中元素的数目。

        :return: 整数，元素个数
        """
        return len(self.items)
