"""贪心（对应《Hello 算法》第 15 章「贪心」）。

每一步都选当下看起来最好的，不回头。简单高效，但只有满足「贪心选择性质」的问题
才能得到最优解，所以要先证明（或举反例）再用。
《Python数据结构与算法分析》没有单独成章，第 7 章的 Prim 最小生成树和 Dijkstra
最短路径都是贪心。

书上的例子：

- 零钱兑换的贪心解法（以及它什么时候不对）
- 分数背包
- 最大容量问题
- 最大切分乘积

参考（在线版，节号和纸质书不一样）：

- 《Hello 算法》第 15 章 贪心
  https://www.hello-algo.com/chapter_greedy/
- 《Python数据结构与算法分析》没有单独讲；相关的看 7.20 Dijkstra’s Algorithm
  https://runestone.academy/ns/books/published/pythonds/Graphs/DijkstrasAlgorithm.html
- 《Python数据结构与算法分析》没有单独讲；相关的看 7.22 Prim’s Spanning Tree Algorithm
  https://runestone.academy/ns/books/published/pythonds/Graphs/PrimsSpanningTreeAlgorithm.html
"""
