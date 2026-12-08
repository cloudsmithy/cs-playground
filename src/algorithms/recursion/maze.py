"""探索迷宫 searchFrom：帮小乌龟找到走出迷宫的路（4.6 节，代码清单 4-10 ~ 4-13）。

迷宫分成一个个格子，要么是空的，要么是墙。从起点出发，依次试着往北、南、西、东走一格，
走到新格子后用同样的办法接着找。为了不在两个格子之间来回走，走过的格子要做记号
（书上比喻成丢面包屑）。走到迷宫边缘的空格子就算找到出口。

迷宫数据文件的格式：每行一样长，``+`` 是墙，空格是空格子，``S`` 是起点，
每一行（包括最后一行）都要以换行结尾。同目录下的 ``maze.txt`` 是一个例子。

``Maze`` 负责读文件、用 turtle 把迷宫和小乌龟的位置画出来；``searchFrom`` 是递归搜索。
创建 ``Maze`` 会打开 turtle 窗口，运行要有图形界面：

    from pathlib import Path

    maze = Maze(str(Path(__file__).with_name("maze.txt")))
    maze.drawMaze()
    maze.updatePosition(maze.startRow, maze.startCol)
    searchFrom(maze, maze.startRow, maze.startCol)

格子状态用下面几个字符表示，``updatePosition`` 会把它们写进迷宫的内部表示里。

- ``Maze(mazeFileName)``：读入迷宫文件，找到起点
- ``drawMaze()``：画出迷宫
- ``updatePosition(row, col, val=None)``：移动小乌龟，可选地改格子状态
- ``isExit(row, col)``：是否是出口（在第 0 行、第 0 列、最后一行或最后一列）
- ``maze[row][col]``：读某一格的状态
- ``searchFrom(maze, startRow, startColumn)``：从某一格开始找出口，返回是否找到

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》4.11 Exploring a Maze
  https://runestone.academy/ns/books/published/pythonds/Recursion/ExploringaMaze.html
- 《Hello 算法》没有单独讲；走不通就退回的思路看 13.1 回溯算法
  https://www.hello-algo.com/chapter_backtracking/backtracking_algorithm/
"""

import turtle

START = "S"
"""起点。"""
OBSTACLE = "+"
"""墙。"""
TRIED = "."
"""走过的格子。"""
DEAD_END = "-"
"""死胡同：走过，但从这里出不去。"""
PART_OF_PATH = "O"
"""出路上的格子。"""


class Maze:
    """迷宫：读入迷宫文件，用 turtle 画出迷宫和小乌龟的移动。

    实例属性（在 ``__init__`` 里设置）：

    - ``mazelist``：迷宫的内部表示，``list[list[str]]``，每行一个列表，每格一个字符
    - ``startRow``、``startCol``：起点的行号和列号
    - ``rowsInMaze``、``columnsInMaze``：行数和列数
    - ``xTranslate``、``yTranslate``：把第几行第几列换成画布坐标时要加的偏移，
      让迷宫的中心落在画布原点
    - ``t``：画图用的小乌龟
    - ``wn``：turtle 的画布窗口
    """

    def __init__(self, mazeFileName):
        """读入迷宫文件，建立内部表示，记下起点位置，并准备好 turtle 画布。

        :param mazeFileName: 迷宫数据文件的路径
        """
        rowsInMaze = 0
        columnsInMaze = 0
        self.mazelist = []
        with open(mazeFileName) as mazeFile:
            for line in mazeFile:
                rowList = []
                col = 0
                # 书上写的是 line[:-1]，去掉行尾换行；所以文件每一行都要以换行结尾
                for ch in line[:-1]:
                    rowList.append(ch)
                    if ch == START:
                        self.startRow = rowsInMaze
                        self.startCol = col
                    col = col + 1
                rowsInMaze = rowsInMaze + 1
                self.mazelist.append(rowList)
                columnsInMaze = len(rowList)

        self.rowsInMaze = rowsInMaze
        self.columnsInMaze = columnsInMaze
        # 第 0 行在最上面、第 0 列在最左边；减去一半，迷宫的中心就在画布原点
        self.xTranslate = -columnsInMaze / 2
        self.yTranslate = rowsInMaze / 2
        self.t = turtle.Turtle()
        self.t.shape("turtle")
        self.wn = turtle.Screen()
        # 让画布的一个单位正好是一格，左下角和右上角各留半格
        self.wn.setworldcoordinates(
            -(columnsInMaze - 1) / 2 - 0.5,
            -(rowsInMaze - 1) / 2 - 0.5,
            (columnsInMaze - 1) / 2 + 0.5,
            (rowsInMaze - 1) / 2 + 0.5,
        )

    def drawMaze(self):
        """把迷宫里的墙画到屏幕上，不返回任何值。"""

    def drawCenteredBox(self, x, y, color):
        """以 (x, y) 为中心画一个边长为 1、填充 color 的方块，不返回任何值。

        :param x: 中心的横坐标（画布坐标）
        :param y: 中心的纵坐标（画布坐标）
        :param color: 填充颜色
        """

    def moveTurtle(self, x, y):
        """把小乌龟移到第 y 行第 x 列对应的画布位置，不画线，不返回任何值。

        :param x: 列号
        :param y: 行号
        """

    def dropBreadcrumb(self, color):
        """在小乌龟当前位置点一个 color 颜色的点，不返回任何值。

        :param color: 点的颜色
        """

    def updatePosition(self, row, col, val=None):
        """把小乌龟移到 (row, col)；传了 val 就把这一格改成 val 并按状态点上颜色。

        颜色：出路绿色，走过黑色，墙和死胡同红色。不返回任何值。

        :param row: 行号
        :param col: 列号
        :param val: 新的格子状态（``TRIED``、``DEAD_END``、``PART_OF_PATH`` 等），
            不传表示只移动不改状态
        """

    def isExit(self, row, col):
        """检查 (row, col) 是否在迷宫边缘：第 0 行、第 0 列、最后一行或最后一列。

        :param row: 行号
        :param col: 列号
        :return: 布尔值，在边缘返回 True
        """

    def __getitem__(self, idx):
        """返回第 idx 行，让 ``maze[row][col]`` 能读到某一格的状态。

        :param idx: 行号
        :return: 这一行的格子列表
        """


def searchFrom(maze, startRow, startColumn):
    """从 (startRow, startColumn) 开始递归地找出口。

    找的过程中会用 ``maze.updatePosition`` 标记格子：走过的标 ``TRIED``，
    出路上的标 ``PART_OF_PATH``，出不去的标 ``DEAD_END``。

    :param maze: 迷宫
    :param startRow: 开始的行号
    :param startColumn: 开始的列号
    :return: 布尔值，从这一格能走到出口返回 True
    """
