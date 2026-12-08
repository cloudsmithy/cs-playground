"""查找（对应书上第 5 章「搜索和排序」的搜索部分）。

在一组数据里找某个元素在不在、在哪里。

- ``sequential_search``：顺序查找 sequentialSearch、orderedSequentialSearch，O(n)
- ``binary_search``：二分查找 binarySearch、binarySearchRecursive，要求有序，O(log n)

《Hello 算法》第 10 章补充：二分查找插入点、二分查找左右边界、
用哈希表把线性查找优化成 O(1)（两数之和）。
散列查找平均 O(1)，用到的散列表在 ``data_structures/hashing/``。

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》5.3 The Sequential Search
  https://runestone.academy/ns/books/published/pythonds/SortSearch/TheSequentialSearch.html
- 《Python数据结构与算法分析》5.4 The Binary Search
  https://runestone.academy/ns/books/published/pythonds/SortSearch/TheBinarySearch.html
- 《Hello 算法》第 10 章 搜索
  https://www.hello-algo.com/chapter_searching/
"""
