"""分形树 tree：用 turtle 递归地画一棵树（4.4 节，代码清单 4-6）。

分形是放大多少倍看都是同样形状的图形。一棵树可以看成：一段树干，
上面长着一棵往右的小树和一棵往左的小树，小树又是同样的结构，只是更小。

书上的画法：右转 20 度画右子树（树枝短 15），再左转 40 度画左子树（树枝短 10），
最后转回来、退回树干底部，让小乌龟回到出发时的位置和朝向。树枝不长于 5 时停止。

运行要有图形界面，会弹出一个窗口：

    from turtle import Turtle

    t = Turtle()
    t.left(90)
    t.up()
    t.backward(300)
    t.down()
    t.color("green")
    tree(110, t)
    t.getscreen().exitonclick()

- ``tree(branchLen, t)``：画分形树

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》4.7 Visualizing Recursion
  https://runestone.academy/ns/books/published/pythonds/Recursion/VisualizingRecursion.html
- 《Hello 算法》没有单独讲；递归本身看 2.2 迭代与递归
  https://www.hello-algo.com/chapter_computational_complexity/iteration_and_recursion/
"""


def tree(branchLen, t):
    """从当前位置朝当前方向画一棵分形树，画完小乌龟回到原位，不返回任何值。

    :param branchLen: 树干的长度，不大于 5 时什么都不画
    :param t: 用来画图的小乌龟
    """
