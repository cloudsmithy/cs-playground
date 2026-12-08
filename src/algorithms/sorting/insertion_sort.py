"""插入排序：把每个元素插进前面已经排好的部分里（第 5 章）。

就像打扑克抓牌：手里的牌已经排好，新抓一张，从右往左找到它的位置插进去。
最坏 O(n²)；列表本来就差不多有序时很快，接近 O(n)。

书上的写法是「挪」不是「换」：比新元素大的往右挪一格，最后把新元素放进空出来的位置。

原地排序：直接改 alist，不返回值，跟 ``list.sort`` 一样。

和在线版的名字对应：``insertionSort`` 是 ``insertion_sort``。

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》5.9 The Insertion Sort
  https://runestone.academy/ns/books/published/pythonds/SortSearch/TheInsertionSort.html
- 《Hello 算法》11.4 插入排序
  https://www.hello-algo.com/chapter_sorting/insertion_sort/
"""


def insertionSort(alist):
    """插入排序，把 alist 原地排成升序，不返回值。

    :param alist: 要排序的列表，元素之间要能用 ``>`` 比较大小
    """
