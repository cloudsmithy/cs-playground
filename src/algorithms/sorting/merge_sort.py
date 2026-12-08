"""归并排序：对半分开，两半各自排好，再合并成一个（第 5 章）。

分治的典型例子：拆到只剩 0 或 1 个元素（天然有序，这是基本情况），
再两两合并。合并两个有序列表时，每次从两个列表开头取较小的那个。
时间 O(n log n)，但合并时要额外的 O(n) 空间。

书上的写法：用切片分成左右两半，分别递归排序，再把合并结果写回 alist。
《Hello 算法》的写法不切片，用 left、mid、right 下标表示子数组，另写一个 ``merge``。
本仓库按第一本，只有一个函数。

原地排序：直接改 alist，不返回值，跟 ``list.sort`` 一样。

和在线版的名字对应：``mergeSort`` 是 ``merge_sort``。

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》5.11 The Merge Sort
  https://runestone.academy/ns/books/published/pythonds/SortSearch/TheMergeSort.html
- 《Hello 算法》11.6 归并排序
  https://www.hello-algo.com/chapter_sorting/merge_sort/
"""


def mergeSort(alist):
    """归并排序，把 alist 原地排成升序（排好的结果写回 alist），不返回值。

    :param alist: 要排序的列表，元素之间要能用 ``<=`` 比较大小
    """
