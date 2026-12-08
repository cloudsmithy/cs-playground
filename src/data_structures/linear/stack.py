"""栈 Stack：后进先出（LIFO, Last In First Out）的有序集合。

元素只能从同一端（栈顶）添加和移除，最后放进去的最先拿出来，
就像一摞盘子，只能从最上面放、从最上面拿。

抽象数据类型（ADT）定义的操作：

- ``Stack()``：创建一个空栈
- ``push(item)``：把元素放到栈顶，不返回值
- ``pop()``：移除并返回栈顶元素
- ``peek()``：返回栈顶元素，但不移除
- ``isEmpty()``：栈是否为空，返回布尔值
- ``size()``：元素个数，返回整数

常见用途：括号匹配、表达式求值（中缀转后缀）、撤销操作、深度优先搜索、
函数调用栈。

拓展阅读：``docs/further-reading/data_structures/linear/stack.md``

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》3.4 The Stack Abstract Data Type
  https://runestone.academy/ns/books/published/pythonds/BasicDS/TheStackAbstractDataType.html
- 《Python数据结构与算法分析》3.5 Implementing a Stack in Python
  https://runestone.academy/ns/books/published/pythonds/BasicDS/ImplementingaStackinPython.html
- 《Hello 算法》5.1 栈
  https://www.hello-algo.com/chapter_stack_and_queue/stack/
"""


class Stack:
    """基于 Python 列表实现的栈（后进先出，LIFO）。

    实现方式按书上的写法：底层用 Python 列表，列表末尾当栈顶。

    时间复杂度：

    - push：摊还 O(1)，``append`` 偶尔需要扩容
    - pop / peek：O(1)，都在列表末尾操作
    - isEmpty / size：O(1)
    """

    def __init__(self):
        """初始化一个空栈。"""
        self.items = []

    def push(self, item):
        """将元素压入栈顶，不返回任何值。

        :param item: 要入栈的元素
        """
        self.items.append(item)

    def pop(self):
        """移除并返回栈顶元素。

        :return: 被移除的栈顶元素
        :raises IndexError: 栈为空时
        """
        return self.items.pop()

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
