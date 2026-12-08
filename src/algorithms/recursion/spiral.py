"""螺旋线 drawSpiral：用 turtle 递归地画一条往里收的方形螺旋线（4.4 节，代码清单 4-5）。

turtle 是 Python 自带的绘图模块：小乌龟向前走、左转右转，尾巴放下时走过的地方会留下线。
每画完一条边，下一条边短一点，直到长度不大于 0。

运行要有图形界面，会弹出一个窗口：

    from turtle import Turtle

    t = Turtle()
    drawSpiral(t, 100)
    t.getscreen().exitonclick()

注意：书上代码清单 4-5 的判断写成了 ``if len > 0``，``len`` 是内置函数，
应该是参数 ``lineLen``。

- ``drawSpiral(myTurtle, lineLen)``：画螺旋线

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》4.7 Visualizing Recursion
  https://runestone.academy/ns/books/published/pythonds/Recursion/VisualizingRecursion.html
- 《Hello 算法》没有单独讲；递归本身看 2.2 迭代与递归
  https://www.hello-algo.com/chapter_computational_complexity/iteration_and_recursion/
"""


def drawSpiral(myTurtle, lineLen):
    """从当前位置开始画方形螺旋线，每条边比上一条短 5，不返回任何值。

    :param myTurtle: 用来画图的小乌龟
    :param lineLen: 第一条边的长度，不大于 0 时什么都不画
    """
