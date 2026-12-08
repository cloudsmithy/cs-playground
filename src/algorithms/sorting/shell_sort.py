"""希尔排序：先按间隔分组做插入排序，再逐步缩小间隔（第 5 章）。

间隔为 gap 时，下标 0、gap、2·gap……是一组，1、1+gap……是另一组，
每组各做一次插入排序。
间隔大的时候元素一下能挪很远，等间隔缩到 1，列表已经差不多有序，
最后一遍普通插入排序就很快。书上的间隔从 n // 2 开始，每次减半。
复杂度在 O(n) 和 O(n²) 之间，和间隔怎么选有关。

- ``shellSort(alist)``：希尔排序
- ``gapInsertionSort(alist, start, gap)``：对从 start 开始、间隔为 gap 的那一组
  做插入排序

原地排序：直接改 alist，不返回值，跟 ``list.sort`` 一样。

和在线版的名字对应：``shellSort`` 是 ``shell_sort``，
``gapInsertionSort`` 是 ``gap_insertion_sort``。

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》5.10 The Shell Sort
  https://runestone.academy/ns/books/published/pythonds/SortSearch/TheShellSort.html
- 《Hello 算法》没有单独讲；它是插入排序的改进，先看 11.4 插入排序
  https://www.hello-algo.com/chapter_sorting/insertion_sort/
"""


def shellSort(alist):
    """希尔排序，把 alist 原地排成升序，不返回值。

    :param alist: 要排序的列表，元素之间要能用 ``>`` 比较大小
    """


def gapInsertionSort(alist, start, gap):
    """对 alist 里下标为 start、start + gap、start + 2·gap……的元素做插入排序，不返回值。

    :param alist: 要排序的列表
    :param start: 这一组的第一个下标
    :param gap: 间隔，为 1 时就是普通的插入排序
    """
