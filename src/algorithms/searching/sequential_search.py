"""顺序查找：从头到尾一个一个比，看要找的元素在不在列表里（第 5 章）。

就像在一摞没整理过的卷子里找某个人的那张，只能一张一张翻。

书上有两个版本，都在这个文件里：

- ``sequentialSearch(alist, item)``：无序列表，找不到时要比完所有元素，O(n)
- ``orderedSequentialSearch(alist, item)``：升序列表，碰到比 item 大的元素就能
  提前停下，找不到时平均少比一半，但还是 O(n)

两个函数都只回答「在不在」，返回布尔值，不返回下标（书上的定义）。

和在线版的名字对应：在线版现在用 snake_case，``sequentialSearch`` 是
``sequential_search``，``orderedSequentialSearch`` 是 ``ordered_sequential_search``。

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》5.3 The Sequential Search
  https://runestone.academy/ns/books/published/pythonds/SortSearch/TheSequentialSearch.html
- 《Hello 算法》没有单独讲；几种查找方法的对比看 10.5 重识搜索算法
  https://www.hello-algo.com/chapter_searching/searching_algorithm_revisited/
"""


def sequentialSearch(alist, item):
    """在 alist 里从头到尾找 item。

    :param alist: 要查找的列表，不要求有序
    :param item: 要找的元素
    :return: 布尔值，找到返回 True，找不到（包括空列表）返回 False
    """
    pos = 0
    while pos < len(alist):
        if alist[pos] == item:
            return True
        pos += 1
    return False


def orderedSequentialSearch(alist, item):
    """在升序列表 alist 里从头往后找 item，碰到比 item 大的元素就停。

    :param alist: 按升序排好的列表，元素之间要能用 ``>`` 比较大小
    :param item: 要找的元素
    :return: 布尔值，找到返回 True，找不到（包括空列表）返回 False
    """
    pos = 0
    while pos < len(alist):
        if alist[pos] == item:
            return True
        if alist[pos] > item:
            return False
        pos += 1
    return False
