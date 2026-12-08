"""谢尔平斯基三角形 sierpinski：用 turtle 递归地画三路分形（4.4 节，代码清单 4-7）。

从一个大三角形开始，连接三条边的中点，把它分成 4 个小三角形；
中间那个不管，对另外 3 个重复同样的分割。分割几层由「度」（degree）决定，
每深一层度减 1，到 0 停止。每一层用不同的颜色填充。

书上的颜色表有 7 种颜色，按度取颜色，所以度最大是 6。

运行要有图形界面，会弹出一个窗口：

    from turtle import Turtle

    t = Turtle()
    sierpinski([(-500, -250), (0, 500), (500, -250)], 5, t)
    t.getscreen().exitonclick()

- ``drawTriangle(points, color, myTurtle)``：画一个填充颜色的三角形
- ``getMid(p1, p2)``：两点的中点
- ``sierpinski(points, degree, myTurtle)``：画谢尔平斯基三角形

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》4.8 Sierpinski Triangle
  https://runestone.academy/ns/books/published/pythonds/Recursion/SierpinskiTriangle.html
- 《Hello 算法》没有单独讲；拆成三个小三角形的思路看 12.1 分治算法
  https://www.hello-algo.com/chapter_divide_and_conquer/divide_and_conquer/
"""


def drawTriangle(points, color, myTurtle):
    """以 3 个点为顶点画一个三角形，用 color 填充，不返回任何值。

    :param points: 三角形的 3 个顶点，每个点是 ``(x, y)`` 元组
    :param color: 填充颜色，比如 ``"blue"``
    :param myTurtle: 用来画图的小乌龟
    """


def getMid(p1, p2):
    """返回两点连线的中点。

    :param p1: 第一个点
    :param p2: 第二个点
    :return: 中点 (x, y)
    """


def sierpinski(points, degree, myTurtle):
    """以 3 个点为最外层三角形，画 degree 度的谢尔平斯基三角形，不返回任何值。

    :param points: 最外层三角形的 3 个顶点
    :param degree: 度，即分割几层，0~6
    :param myTurtle: 用来画图的小乌龟
    """
