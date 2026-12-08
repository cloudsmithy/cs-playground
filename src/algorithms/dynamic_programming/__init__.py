"""动态规划（对应《Hello 算法》第 14 章「动态规划」）。

把问题拆成重叠的子问题，记住每个子问题的答案，后面直接查表，不重复算。
能用动态规划的问题有三个特点：最优子结构、重叠子问题、无后效性。
《Python数据结构与算法分析》第 4 章的找零问题讲了从递归到动态规划。

书上的例子：

- 爬楼梯（暴力递归 → 记忆化搜索 → 动态规划 → 空间优化）
- 最小路径和
- 0-1 背包
- 完全背包、零钱兑换
- 编辑距离
- 找零问题（《Python数据结构与算法分析》第 4 章）

参考（在线版，节号和纸质书不一样）：

- 《Hello 算法》第 14 章 动态规划
  https://www.hello-algo.com/chapter_dynamic_programming/
- 《Python数据结构与算法分析》4.12 Dynamic Programming
  https://runestone.academy/ns/books/published/pythonds/Recursion/DynamicProgramming.html
"""
