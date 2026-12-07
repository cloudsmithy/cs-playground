class Stack:
    """基于 Python 列表实现的栈（后进先出，LIFO）。

    列表末尾作为栈顶，push / pop 都在末尾操作，时间复杂度为 O(1)。
    """

    def __init__(self):
        """初始化一个空栈。"""
        self.items = []

    def push(self, item):
        """将元素压入栈顶。

        :param item: 要入栈的元素
        :return: 入栈后的内部列表
        """
        self.items.append(item)
        return self.items

    def pop(self):
        """移除栈顶元素。

        注意：返回的是移除后的内部列表，而不是被移除的元素。

        :return: 出栈后的内部列表
        :raises IndexError: 栈为空时
        """
        self.items.pop()
        return self.items

    def peek(self):
        """查看栈顶元素，但不移除。

        :return: 栈顶元素
        :raises IndexError: 栈为空时
        """
        return self.items[-1]

    def isEmpty(self):
        """判断栈是否为空。

        :return: 为空返回 True，否则返回 False
        """
        return not self.items

    def size(self):
        """返回栈中元素的个数。

        :return: 元素个数
        """
        return len(self.items)
