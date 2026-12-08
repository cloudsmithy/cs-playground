"""冒泡排序：一遍遍比较相邻的两个元素，顺序不对就交换（第 5 章）。

每一遍都把还没排好的部分里最大的元素「冒」到最后，就像水里的气泡往上浮。
n 个元素最多走 n - 1 遍，比较次数 O(n²)。

书上有两个版本，都在这个文件里：

- ``bubbleSort(alist)``：老老实实走完 n - 1 遍
- ``shortBubbleSort(alist)``：短冒泡，某一遍一次交换都没有，说明已经排好，提前停

原地排序：直接改 alist，不返回值，跟 ``list.sort`` 一样。

和在线版的名字对应：``bubbleSort`` 是 ``bubble_sort``，
``shortBubbleSort`` 是 ``bubble_sort_short``。

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》5.7 The Bubble Sort
  https://runestone.academy/ns/books/published/pythonds/SortSearch/TheBubbleSort.html
- 《Hello 算法》11.3 冒泡排序
  https://www.hello-algo.com/chapter_sorting/bubble_sort/
"""


def bubbleSort(alist):
    """冒泡排序，把 alist 原地排成升序，不返回值。

    :param alist: 要排序的列表，元素之间要能用 ``>`` 比较大小
    """


def shortBubbleSort(alist):
    """短冒泡排序：某一遍没有发生交换就提前结束，把 alist 原地排成升序，不返回值。

    :param alist: 要排序的列表，元素之间要能用 ``>`` 比较大小
    """
