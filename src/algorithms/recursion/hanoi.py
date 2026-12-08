"""汉诺塔 moveTower：把一叠盘子从一根柱子搬到另一根（4.5 节，代码清单 4-8、4-9）。

有 3 根柱子，起点柱子上的盘子从下往上由大到小叠着。规则：
每次只能搬一个盘子，大盘子不能放在小盘子上面。
借助中间柱子，把整叠盘子搬到终点柱子。n 个盘子最少要搬 2^n - 1 次。

``moveTower`` 只负责安排顺序，真正「搬一次」由 ``moveDisk`` 打印出来。
柱子的状态没有用数据结构存，靠的是调用栈（书上的提示：要显式存，就用 3 个 Stack）。

    >>> moveTower(2, "A", "C", "B")
    moving disk from A to B
    moving disk from A to C
    moving disk from B to C

书上的 ``moveDisk`` 用 ``%d`` 打印，柱子是整数，还多打了一个换行；
这里柱子用字符串，每步打印一行。

- ``moveTower(height, fromPole, toPole, withPole)``：搬一叠盘子
- ``moveDisk(fp, tp)``：搬一个盘子，打印一行

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》4.10 Tower of Hanoi
  https://runestone.academy/ns/books/published/pythonds/Recursion/TowerofHanoi.html
- 《Hello 算法》12.4 汉诺塔问题
  https://www.hello-algo.com/chapter_divide_and_conquer/hanota_problem/
"""


def moveTower(height, fromPole, toPole, withPole):
    """借助 withPole，把 fromPole 上 height 个盘子搬到 toPole，不返回任何值。

    每搬一个盘子调用一次 ``moveDisk``。

    :param height: 盘子的个数，为 0 时什么都不做
    :param fromPole: 起点柱子
    :param toPole: 终点柱子
    :param withPole: 中间柱子
    """


def moveDisk(fp, tp):
    """把一个盘子从 fp 搬到 tp，不返回任何值。

    打印一行 ``moving disk from {fp} to {tp}``。

    :param fp: 起点柱子
    :param tp: 终点柱子
    """
