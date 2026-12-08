"""searchFrom / Maze 的单元测试。

创建 Maze 会打开 turtle 窗口，测试里把 turtle 的 Turtle、Screen 换成什么都不做的
假对象，这样不用图形界面也能测读文件的部分。
"""

from pathlib import Path

import pytest

from algorithms.recursion import maze as maze_module
from algorithms.recursion.maze import Maze

MAZE_TXT = Path(maze_module.__file__).with_name("maze.txt")


class FakeTurtle:
    """假的 turtle 对象：任何方法调用都什么都不做。"""

    def __getattr__(self, name):
        return lambda *args, **kwargs: None


@pytest.fixture(autouse=True)
def no_window(monkeypatch):
    """每个测试都把 turtle 换成假的，不开窗口。"""
    monkeypatch.setattr(maze_module.turtle, "Turtle", FakeTurtle)
    monkeypatch.setattr(maze_module.turtle, "Screen", FakeTurtle)


@pytest.fixture
def write_maze(tmp_path):
    """把几行文字写成迷宫文件（每行都以换行结尾），返回路径。"""

    def write(*lines):
        path = tmp_path / "maze.txt"
        path.write_text("".join(line + "\n" for line in lines))
        return str(path)

    return write


# ---------- Maze.__init__：读文件 ----------
def test_reads_rows_and_columns(write_maze):
    """行数、列数和文件一致。"""
    maze = Maze(write_maze("+++++", "+S  +", "+++++"))
    assert maze.rowsInMaze == 3
    assert maze.columnsInMaze == 5


def test_finds_start(write_maze):
    """记下 S 所在的行号和列号。"""
    maze = Maze(write_maze("+++++", "+   +", "+ S +", "+++++"))
    assert (maze.startRow, maze.startCol) == (2, 2)


def test_start_on_first_row(write_maze):
    """S 在第 0 行第 0 列也能找到。"""
    maze = Maze(write_maze("S++", "+ +", "+++"))
    assert (maze.startRow, maze.startCol) == (0, 0)


def test_mazelist_matches_file(write_maze):
    """内部表示每行一个列表、每格一个字符，去掉了行尾换行。"""
    lines = ("+++", "+S ", "+++")
    maze = Maze(write_maze(*lines))
    assert maze.mazelist == [list(line) for line in lines]


def test_keeps_spaces(write_maze):
    """空格子就是空格，不会被去掉。"""
    maze = Maze(write_maze("+  S  +"))
    assert maze.mazelist == [list("+  S  +")]
    assert maze.columnsInMaze == 7


def test_single_cell(write_maze):
    """只有一格的迷宫：1 行 1 列，起点在 (0, 0)。"""
    maze = Maze(write_maze("S"))
    assert maze.mazelist == [["S"]]
    assert (maze.rowsInMaze, maze.columnsInMaze) == (1, 1)
    assert (maze.startRow, maze.startCol) == (0, 0)


def test_translate_centers_maze(write_maze):
    """坐标偏移是列数、行数的一半，让迷宫中心落在画布原点。"""
    maze = Maze(write_maze("++++", "+S +", "++++"))
    assert maze.xTranslate == -4 / 2
    assert maze.yTranslate == 3 / 2


def test_creates_turtle_and_screen(write_maze):
    """准备好了小乌龟和画布。"""
    maze = Maze(write_maze("S"))
    assert isinstance(maze.t, FakeTurtle)
    assert isinstance(maze.wn, FakeTurtle)


# ---------- Maze.__init__：仓库里的例子迷宫 ----------
def test_example_maze_file():
    """仓库自带的 maze.txt：11 行 16 列，起点在第 1 行第 1 列。"""
    maze = Maze(str(MAZE_TXT))
    assert (maze.rowsInMaze, maze.columnsInMaze) == (11, 16)
    assert (maze.startRow, maze.startCol) == (1, 1)
    assert maze.mazelist[maze.startRow][maze.startCol] == "S"


def test_example_rows_same_length():
    """例子迷宫每一行一样长。"""
    maze = Maze(str(MAZE_TXT))
    assert all(len(row) == maze.columnsInMaze for row in maze.mazelist)
