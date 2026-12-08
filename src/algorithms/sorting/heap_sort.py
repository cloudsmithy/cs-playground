"""堆排序：先建成大顶堆，再一次次把堆顶（最大值）换到最后（《Hello 算法》第 11 章）。

大顶堆的堆顶永远是最大值。把堆顶和最后一个元素交换，最大值就到了该在的位置；
堆的长度减一，再从堆顶往下堆化，恢复成堆。重复 n - 1 次就排好了。
时间 O(n log n)，不要额外空间。

堆直接建在 alist 上，不用 ``data_structures.tree.binary_heap.BinaryHeap``：
那是小顶堆，而且要另开一个列表。下标规则一样：i 的子节点是 2i + 1、2i + 2。

《Python数据结构与算法分析》没有讲这个排序，但第 6 章讲了二叉堆，见下面的参考。

- ``heapSort(alist)``：堆排序
- ``siftDown(alist, n, i)``：堆的长度是 n，从下标 i 开始往下堆化

原地排序：直接改 alist，不返回值，跟 ``list.sort`` 一样。

和《Hello 算法》的名字对应：``heap_sort`` 改成 ``heapSort``，
``sift_down`` 改成 ``siftDown``。

参考（在线版，节号和纸质书不一样）：

- 《Hello 算法》11.7 堆排序
  https://www.hello-algo.com/chapter_sorting/heap_sort/
- 《Hello 算法》8.2 建堆操作
  https://www.hello-algo.com/chapter_heap/build_heap/
- 《Python数据结构与算法分析》没有单独讲；二叉堆看 6.11 Binary Heap Implementation
  https://runestone.academy/ns/books/published/pythonds/Trees/BinaryHeapImplementation.html
"""


def heapSort(alist):
    """堆排序，把 alist 原地排成升序，不返回值。

    :param alist: 要排序的列表，元素之间要能用 ``>`` 比较大小
    """


def siftDown(alist, n, i):
    """把 alist 的前 n 个元素看成大顶堆，从下标 i 开始往下堆化，不返回值。

    i 比它的子节点小，就和较大的那个子节点交换，一直换到不用换或者到了底。

    :param alist: 存堆的列表
    :param n: 堆的长度，只看 alist[0..n-1]
    :param i: 从哪个下标开始往下堆化
    """
