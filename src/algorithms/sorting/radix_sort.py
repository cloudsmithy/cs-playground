"""基数排序：从个位开始，按每一位分别做一次稳定的计数排序（《Hello 算法》第 11 章）。

先按个位排，再按十位排，再按百位……每一位都用计数排序（这一位只有 0~9 十种值）。
因为每一遍都是稳定的，高位相同的元素会保留低位排好的顺序，最后整体就有序了。
d 是最大值的位数，时间 O(d·(n + 10))。

《Python数据结构与算法分析》没有讲这个排序。

- ``radixSort(alist)``：基数排序
- ``digit(num, exp)``：取 num 的某一位，exp 是 1、10、100……
- ``countingSortDigit(alist, exp)``：按 exp 那一位做一次稳定的计数排序

原地排序：直接改 alist，不返回值，跟 ``list.sort`` 一样。

和《Hello 算法》的名字对应：``radix_sort`` 改成 ``radixSort``，
``counting_sort_digit`` 改成 ``countingSortDigit``，``digit`` 不变。

参考（在线版，节号和纸质书不一样）：

- 《Hello 算法》11.10 基数排序
  https://www.hello-algo.com/chapter_sorting/radix_sort/
"""


def radixSort(alist):
    """基数排序，把 alist 原地排成升序，不返回值。

    :param alist: 要排序的列表，元素都是非负整数
    """


def digit(num, exp):
    """取 num 的某一位数字。

    :param num: 非负整数
    :param exp: 1 表示个位，10 表示十位，100 表示百位，依此类推
    :return: 整数，0~9
    """


def countingSortDigit(alist, exp):
    """按 exp 那一位，对 alist 做一次稳定的计数排序，原地修改，不返回值。

    :param alist: 要排序的列表，元素都是非负整数
    :param exp: 按哪一位排，1 表示个位，10 表示十位，依此类推
    """
