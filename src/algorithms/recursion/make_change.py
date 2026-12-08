"""找零问题：用最少的硬币凑出找零金额（4.7 节「动态规划」，代码清单 4-14 ~ 4-17）。

比如面值有 1、5、10、25 分，找 63 分最少要 6 枚。「每次先拿最大面值」的贪心做法
在这组面值上碰巧对，但面值多一个 21 分时就错了：
63 分最少是 3 枚 21 分，贪心还是给 6 枚。

书上从同一个问题一步步改进，四个函数都在这个文件里：

- ``recMC(coinValueList, change)``：纯递归（代码清单 4-14）。结果对，
  但同一个金额会被重复算非常多次，找 63 分要递归六千多万次，测试只用小金额
- ``recDC(coinValueList, change, knownResults)``：递归 + 查询表（代码清单 4-15）。
  算过的金额记在表里，下次直接用。书上说这叫记忆化（缓存），还不是动态规划
- ``dpMakeChange(coinValueList, change, minCoins, coinsUsed=None)``：动态规划
  （代码清单 4-16、4-17）。不递归，从 0 分开始一路算到 change，
  每一步都只用已经算好的结果
- ``printCoins(coinsUsed, change)``：按 ``dpMakeChange`` 记下的硬币，打印出具体找哪几枚

面值列表里都要有 1 分，保证任何金额都凑得出来。

注意：书上调用 ``recDC([1, 5, 10, 25], 63, [0]*63)`` 的表少了一格，下标 63 会越界，
表的长度要是 ``change + 1``。

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》4.12 Dynamic Programming
  https://runestone.academy/ns/books/published/pythonds/Recursion/DynamicProgramming.html
- 《Hello 算法》14.1 初探动态规划
  https://www.hello-algo.com/chapter_dynamic_programming/intro_to_dynamic_programming/
- 《Hello 算法》14.5 完全背包问题（含零钱兑换）
  https://www.hello-algo.com/chapter_dynamic_programming/unbounded_knapsack_problem/
"""


def recMC(coinValueList, change):
    """用纯递归算出凑出 change 最少要几枚硬币。

    :param coinValueList: 硬币面值，要包含 1
    :param change: 找零金额，大于 0
    :return: 整数，最少的硬币数
    """


def recDC(coinValueList, change, knownResults):
    """用递归加查询表算出凑出 change 最少要几枚硬币。

    knownResults 记录已经算出的结果，0 表示还没算过；函数会往里面填结果。

    :param coinValueList: 硬币面值，要包含 1
    :param change: 找零金额，大于 0
    :param knownResults: 查询表，长度为 ``change + 1``，初始全为 0
    :return: 整数，最少的硬币数
    """


def dpMakeChange(
    coinValueList,
    change,
    minCoins,
    coinsUsed=None,
):
    """用动态规划算出凑出 change 最少要几枚硬币，不递归。

    算完后 ``minCoins[i]`` 是凑出 i 分最少的硬币数（0 <= i <= change）。
    传了 coinsUsed 时，``coinsUsed[i]`` 记下凑出 i 分时最后加的那枚硬币，
    给 ``printCoins`` 用；不传就不记。

    :param coinValueList: 硬币面值，要包含 1
    :param change: 找零金额，不小于 0
    :param minCoins: 结果表，长度为 ``change + 1``，函数会往里面填结果
    :param coinsUsed: 硬币记录表，长度为 ``change + 1``，可选
    :return: 整数，凑出 change 最少的硬币数
    """


def printCoins(coinsUsed, change):
    """按 coinsUsed 的记录，一行一个打印出凑出 change 用的硬币面值，不返回任何值。

    比如面值 [1, 5, 10, 21, 25]、找 63 分时打印三行 21。

    :param coinsUsed: ``dpMakeChange`` 填好的硬币记录表
    :param change: 找零金额
    """
