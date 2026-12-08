"""计数排序：数一数每个值出现了几次，再按值从小到大写回去（《Hello 算法》第 11 章）。

不比较大小。找出最大值 m，开一个长 m + 1 的计数列表，counter[v] 是 v 出现的次数。
再把 counter 变成前缀和，就知道每个值该放在结果的哪一段，倒着遍历原列表放进去，
相等的元素保持原来的先后顺序（稳定）。时间 O(n + m)，m 很大时不划算。

《Hello 算法》先给了一个简单版（直接按次数写回，不稳定），
再给了这个前缀和的完整版，这里写的是完整版。基数排序要用到它的思路。

《Python数据结构与算法分析》没有讲这个排序。

原地排序：直接改 alist，不返回值，跟 ``list.sort`` 一样。

和《Hello 算法》的名字对应：``counting_sort`` 改成 ``countingSort``。

参考（在线版，节号和纸质书不一样）：

- 《Hello 算法》11.9 计数排序
  https://www.hello-algo.com/chapter_sorting/counting_sort/
"""


def countingSort(alist):
    """计数排序，把 alist 原地排成升序，不返回值。

    :param alist: 要排序的列表，元素都是非负整数
    """
