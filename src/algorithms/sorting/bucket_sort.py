"""桶排序：按大小把元素分进几个桶，各桶排好再按顺序拼起来（《Hello 算法》第 11 章）。

就像整理试卷：先按分数段分成几摞（60 以下、60~70……），每摞各自排好，
再一摞一摞叠起来。元素分得越均匀越快，接近 O(n)；全挤进一个桶就退化了。

《Hello 算法》的版本只处理 [0, 1) 之间的小数：开 n // 2 个桶，
元素 x 放进第 ``int(x * 桶数)`` 个桶。桶里用内置的 ``list.sort`` 排，
也可以换成自己写的插入排序。

《Python数据结构与算法分析》没有讲这个排序。

原地排序：直接改 alist，不返回值，跟 ``list.sort`` 一样。

和《Hello 算法》的名字对应：``bucket_sort`` 改成 ``bucketSort``。

参考（在线版，节号和纸质书不一样）：

- 《Hello 算法》11.8 桶排序
  https://www.hello-algo.com/chapter_sorting/bucket_sort/
"""


def bucketSort(alist):
    """桶排序，把 alist 原地排成升序，不返回值。

    :param alist: 要排序的列表，元素都是 [0, 1) 之间的小数
    """
