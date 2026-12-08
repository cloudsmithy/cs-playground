"""二分查找：在有序列表里每次和中间的元素比，一下排除一半（第 5 章）。

就像查字典：翻到中间，要找的词在前半本就只看前半本，不断对半分，
最多比 O(log n) 次。前提是列表已经按升序排好。

书上有两个版本，都在这个文件里：

- ``binarySearch(alist, item)``：循环版，用 first、last 两个下标圈住还没排除的范围
- ``binarySearchRecursive(alist, item)``：递归版，每次把一半切片传给自己。
  书上两个版本都叫 ``binarySearch``，放在一个文件里会重名，所以递归版改了名。
  切片会复制列表，这一版实际比 O(log n) 慢，书上的分析部分讲了为什么

两个函数都只回答「在不在」，返回布尔值（书上的定义）。
《Hello 算法》的版本返回下标、找不到返回 -1，本仓库按第一本。

和在线版的名字对应：``binarySearch`` 是 ``binary_search``，
``binarySearchRecursive`` 是 ``binary_search_rec``。

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》5.4 The Binary Search
  https://runestone.academy/ns/books/published/pythonds/SortSearch/TheBinarySearch.html
- 《Hello 算法》10.1 二分查找
  https://www.hello-algo.com/chapter_searching/binary_search/
- 《Hello 算法》12.2 分治搜索策略（递归版）
  https://www.hello-algo.com/chapter_divide_and_conquer/binary_search_recur/
"""


def binarySearch(alist, item):
    """用循环在升序列表 alist 里二分查找 item。

    :param alist: 按升序排好的列表
    :param item: 要找的元素
    :return: 布尔值，找到返回 True，找不到（包括空列表）返回 False
    """

    first = 0
    last = len(alist) - 1
    while first <= last:
        mid = (first + last) // 2
        if alist[mid] == item:
            return True
        elif alist[mid] < item:
            first = mid + 1
        else:
            last = mid - 1
    return False


def binarySearchRecursive(alist, item):
    """用递归在升序列表 alist 里二分查找 item，每次把一半切片传下去。

    :param alist: 按升序排好的列表
    :param item: 要找的元素
    :return: 布尔值，找到返回 True，找不到（包括空列表）返回 False
    """
