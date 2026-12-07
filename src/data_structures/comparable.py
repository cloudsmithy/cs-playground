"""可比较类型的约束，给需要比大小的结构当泛型上界用。

有序列表、二叉堆、二叉搜索树都要用 ``<`` 比较元素（或键）的大小。
写成 ``class OrderedList[T: Comparable]`` 后，mypy 会检查：

- 放进去的类型必须支持 ``<``：``OrderedList[int]``、``OrderedList[str]`` 可以，
  ``OrderedList[dict[str, int]]`` 会报错
- 实现里写 ``a < b`` 时，mypy 知道 a、b 能比较，不会报错

``Protocol`` 是「结构化类型」：不用继承 Comparable，只要类型有 ``__lt__`` 方法就算符合，
int、str、float、tuple 都自带。
"""

from typing import Any, Protocol


class Comparable(Protocol):
    """支持 ``<`` 比较的类型。"""

    def __lt__(self, other: Any, /) -> bool:
        """``self < other`` 时返回 True。"""
        ...
