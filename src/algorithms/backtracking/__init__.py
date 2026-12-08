"""回溯（对应《Hello 算法》第 13 章「回溯」）。

一步一步试，走不通就退回上一步换一条路，本质是带剪枝的深度优先搜索。
写法套路是「做选择 → 递归 → 撤销选择」。
《Python数据结构与算法分析》没有单独成章，第 4 章的迷宫探索、第 7 章的骑士周游
用的就是回溯。

书上的例子：

- 全排列（有重复元素、无重复元素两种）
- 子集和
- N 皇后

参考（在线版，节号和纸质书不一样）：

- 《Hello 算法》第 13 章 回溯
  https://www.hello-algo.com/chapter_backtracking/
- 《Python数据结构与算法分析》没有单独讲；相关的看 4.11 Exploring a Maze
  https://runestone.academy/ns/books/published/pythonds/Recursion/ExploringaMaze.html
- 《Python数据结构与算法分析》没有单独讲；相关的看 7.13 Implementing Knight’s Tour
  https://runestone.academy/ns/books/published/pythonds/Graphs/ImplementingKnightsTour.html
"""
