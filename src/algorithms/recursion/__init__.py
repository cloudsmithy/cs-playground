"""递归（对应书上第 4 章「递归」）。

下面列表里的节号、代码清单号按纸质书。

函数调用自己，把大问题拆成同样形式的小问题，直到小到可以直接回答（基本情况）。

递归要满足两个条件：

1. **基本情况**：问题小到可以直接给出答案，不再调用自己。
   也叫终止条件、递归出口，说的是同一件事。少了它，函数会一直调用自己，
   直到超出 Python 的递归深度限制，报 ``RecursionError``。
2. **递归调用，并且每次都向基本情况靠近**：调用自己去解决一个更小的同类问题，
   保证最后一定能走到基本情况。

书上的三原则只是把第 2 条拆成了两条（「改变状态、向基本情况靠近」和「调用自己」）。
递归三原则（纸质书 4.2.2 节，在线版 4.4 节）：

1. 递归算法必须有基本情况；
2. 递归算法必须改变其状态并向基本情况靠近；
3. 递归算法必须递归地调用自己。

- ``list_sum``：列表求和 listsum（4.2.1 节）
- ``to_str``：整数转任意进制字符串 toStr，以及用栈实现的 toStrStack（4.2.3、4.3 节）
- ``spiral``：螺旋线 drawSpiral，turtle 绘图（4.4 节）
- ``fractal_tree``：分形树 tree，turtle 绘图（4.4 节）
- ``sierpinski``：谢尔平斯基三角形 sierpinski，turtle 绘图（4.4 节）
- ``hanoi``：汉诺塔 moveTower（4.5 节）
- ``maze``：探索迷宫 searchFrom 和迷宫 Maze，turtle 绘图（4.6 节）；
  例子迷宫在 ``maze.txt``
- ``make_change``：找零问题，从纯递归 recMC、记忆化 recDC
  到动态规划 dpMakeChange（4.7 节）

turtle 绘图的几个要有图形界面才能运行。章末的编程练习（阶乘、反转列表、斐波那契等）
是练习题，放 ``problems``，不放这里。

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》第 4 章 Recursion
  https://runestone.academy/ns/books/published/pythonds/Recursion/toctree.html
- 《Hello 算法》2.2 迭代与递归
  https://www.hello-algo.com/chapter_computational_complexity/iteration_and_recursion/
"""
