"""快速排序：选一个基准值，小的放左边、大的放右边，两边再分别排（第 5 章）。

也是分治，但和归并排序反过来：归并是「先分再合」，合并时干活；
快排是「先分区再分」，分区时干活，分完不用合并。
书上拿第一个元素当基准值。平均 O(n log n)，不要额外的列表；
基准值总选到最大或最小时（比如列表本来就有序）退化成 O(n²)。

- ``quickSort(alist)``：快速排序的入口
- ``quickSortHelper(alist, first, last)``：递归地排 alist[first..last]
- ``partition(alist, first, last)``：分区，返回基准值最后所在的下标（分割点）

原地排序：直接改 alist，不返回值，跟 ``list.sort`` 一样。

和在线版的名字对应：``quickSort`` 是 ``quick_sort``，``quickSortHelper`` 是
``quick_sort_helper``，``partition`` 不变。《Hello 算法》对应的是 ``QuickSort`` 类的
``quick_sort``、``partition`` 方法（书上叫「哨兵划分」）。

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》5.12 The Quicksort
  https://runestone.academy/ns/books/published/pythonds/SortSearch/TheQuickSort.html
- 《Hello 算法》11.5 快速排序
  https://www.hello-algo.com/chapter_sorting/quick_sort/
"""


def quickSort(alist):
    """快速排序，把 alist 原地排成升序，不返回值。

    :param alist: 要排序的列表，元素之间要能用 ``<=`` / ``>=`` 比较大小
    """


def quickSortHelper(alist, first, last):
    """递归地把 alist[first..last]（两端都包含）排成升序，不返回值。

    :param alist: 要排序的列表
    :param first: 这一段的第一个下标
    :param last: 这一段的最后一个下标；first >= last 时什么都不做
    """


def partition(alist, first, last):
    """以 alist[first] 为基准值给 alist[first..last] 分区。

    分完后基准值左边的都不比它大，右边的都不比它小。

    :param alist: 要分区的列表
    :param first: 这一段的第一个下标，也是基准值的位置
    :param last: 这一段的最后一个下标
    :return: 整数，基准值最后所在的下标（分割点）
    """
