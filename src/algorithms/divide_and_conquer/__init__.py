"""分治（对应《Hello 算法》第 12 章「分治」）。

把大问题拆成几个互不相干、形式相同的小问题，分别解决后再合并结果。
能用分治的问题要满足三点：能拆、子问题互相独立、子问题的解能合并。
《Python数据结构与算法分析》没有单独成章，但第 4 章的递归、第 5 章的归并排序和快速排序
都是分治。

书上的例子：

- 二分查找的递归写法
- 用前序遍历和中序遍历构建二叉树
- 汉诺塔

参考（在线版，节号和纸质书不一样）：

- 《Hello 算法》第 12 章 分治
  https://www.hello-algo.com/chapter_divide_and_conquer/
- 《Python数据结构与算法分析》没有单独讲；相关的看 5.11 The Merge Sort
  https://runestone.academy/ns/books/published/pythonds/SortSearch/TheMergeSort.html
- 《Python数据结构与算法分析》没有单独讲；相关的看 5.12 The Quicksort
  https://runestone.academy/ns/books/published/pythonds/SortSearch/TheQuickSort.html
"""
