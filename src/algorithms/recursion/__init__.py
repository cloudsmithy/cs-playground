"""递归（对应书上第 4 章「递归」）。

函数调用自己，把大问题拆成同样形式的小问题，直到小到可以直接回答（基本情况）。
递归三原则：要有基本情况；要不断向基本情况靠近；要调用自己。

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
"""
