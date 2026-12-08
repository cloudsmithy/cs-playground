"""选择排序：每一遍选出最大的元素，一次交换放到最后（第 5 章）。

和冒泡排序一样走 n - 1 遍、比较 O(n²) 次，但每一遍只交换一次。
就像排队按身高站：每次从没排的人里挑最高的，直接站到队尾。

《Python数据结构与算法分析》每遍选**最大**的放到最后；《Hello 算法》每遍选**最小**的
放到最前。两种都对，本仓库按第一本。

原地排序：直接改 alist，不返回值，跟 ``list.sort`` 一样。

和在线版的名字对应：``selectionSort`` 是 ``selection_sort``。

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》5.8 The Selection Sort
  https://runestone.academy/ns/books/published/pythonds/SortSearch/TheSelectionSort.html
- 《Hello 算法》11.2 选择排序
  https://www.hello-algo.com/chapter_sorting/selection_sort/
"""


def selectionSort(alist):
    """选择排序，把 alist 原地排成升序，不返回值。

    :param alist: 要排序的列表，元素之间要能用 ``>`` 比较大小
    """
