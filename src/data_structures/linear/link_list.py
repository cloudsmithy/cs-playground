"""链表 Linked List：由节点串起来的线性集合。

每个节点存一个值和一个指向下一个节点的引用，最后一个节点的引用是 None。
元素在内存里不必连续，靠引用一个接一个连起来，就像寻宝游戏里
每张纸条都写着下一张纸条藏在哪。

和 Python 列表（连续数组）相比：

- 在已知节点后面插入、删除只要改引用，O(1)，不用整体挪动元素
- 按下标访问要从头一个一个走，O(n)；列表是 O(1)
- 每个节点要多存一个引用，更占内存

常见用途：实现栈和队列、LRU 缓存（配合哈希表）、多项式表示、
需要频繁在中间插入删除的场景。
"""


class Node:
    def __init__(self, value, next):
        self.value = value
        self.next = next()

    def add(self, list):
        pass

    def insert(self):
        pass

    def delete(self):
        pass

    def find(self):
        pass
