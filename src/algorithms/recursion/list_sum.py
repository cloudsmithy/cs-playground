"""列表求和 listsum：用递归算出一列数的和。

不用循环，把「一列数的和」看成「第一个数 + 其余数的和」，
其余数的和又是同样的问题，只是列表短了一个。
就像数一摞书的页数：先数最上面那本，剩下的交给下一个人用同样的办法数。

书上先给了循环版（代码清单 4-1），再改写成递归版（代码清单 4-2），
这里写的是递归版。

- 基本情况：书上是只剩一个元素时，和就是它自己。本仓库还约定空列表返回 0
  （和内置 ``sum`` 一样），所以空列表也要当基本情况处理
- 递归：第一个数 + ``listsum(其余的数)``，列表每次短一个，一定会走到基本情况

- ``listsum(numList)``：返回列表所有元素之和

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》4.3 Calculating the Sum of a List of Numbers
  https://runestone.academy/ns/books/published/pythonds/Recursion/CalculatingtheSumofaListofNumbers.html
- 《Python数据结构与算法分析》4.4 The Three Laws of Recursion
  https://runestone.academy/ns/books/published/pythonds/Recursion/TheThreeLawsofRecursion.html
- 《Hello 算法》2.2 迭代与递归
  https://www.hello-algo.com/chapter_computational_complexity/iteration_and_recursion/
"""


def listsum(numList):
    """用递归求列表所有元素之和，不用 for / while 循环。

    :param numList: 要求和的整数列表
    :return: 整数，所有元素之和；空列表返回 0，和内置 ``sum`` 一样
    """
    if len(numList) == 0:
        return 0
    if len(numList) == 1:
        return numList[0]
    else:
        return numList[0] + listsum(numList[1:])
