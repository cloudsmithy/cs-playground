"""二叉树的数组表示 ArrayBinaryTree：把二叉树按层序存进一个列表。

把二叉树从上到下、从左到右一层一层编号，根是 0，按编号存进列表，
空位置存 None。下标 i 的节点，左子节点在 2i + 1，右子节点在 2i + 2，
父节点在 (i - 1) // 2，所以不用存引用，靠下标就能找到父子。
就像电影院的座位号，知道你的座位号就能算出前后排是谁。

完全二叉树用这种方式最省空间，二叉堆就是这么存的；
不完全的树会有很多 None 空位，比较浪费。

这个结构来自《Hello 算法》第 7 章「二叉树数组表示」一节。
《Python数据结构与算法分析》没有单独讲，但第 6 章的二叉堆就是用列表存的完全二叉树。
方法名按本仓库的风格：

- ``ArrayBinaryTree(arr)``：用层序列表创建，空位置是 None
- ``size()``：列表长度（包括 None 空位），返回整数
- ``val(i)``：下标 i 的值，越界或空位返回 None
- ``left(i)`` / ``right(i)`` / ``parent(i)``：左子、右子、父节点的下标，没有返回 None
- ``levelOrder()``：层序遍历，返回值的列表（跳过 None）
- ``preOrder()`` / ``inOrder()`` / ``postOrder()``：前序、中序、后序遍历，返回值的列表

和《Hello 算法》的对应：``level_order`` 等改成 ``levelOrder`` 这样的写法。

常见用途：二叉堆、线段树、完全二叉树的紧凑存储。
"""


class ArrayBinaryTree[T]:
    """用层序列表表示的二叉树：下标 i 的子节点在 2i + 1 和 2i + 2。

    T 是节点值的类型，比如 ArrayBinaryTree[int]。
    """

    def __init__(self, arr: list[T | None]) -> None:
        """用层序列表创建二叉树，空位置用 None 表示。

        :param arr: 按层序排列的节点值
        """

    def size(self) -> int:
        """返回列表长度，包括 None 空位。

        :return: 整数，列表长度
        """

    def val(self, i: int) -> T | None:
        """返回下标 i 的节点值。

        :param i: 节点下标
        :return: 节点值；下标越界或该位置为空返回 None（书上的定义）
        """

    def left(self, i: int) -> int | None:
        """返回下标 i 的左子节点下标。

        :param i: 节点下标
        :return: 左子节点下标 2i + 1；超出列表范围返回 None
        """

    def right(self, i: int) -> int | None:
        """返回下标 i 的右子节点下标。

        :param i: 节点下标
        :return: 右子节点下标 2i + 2；超出列表范围返回 None
        """

    def parent(self, i: int) -> int | None:
        """返回下标 i 的父节点下标。

        :param i: 节点下标
        :return: 父节点下标 (i - 1) // 2；根节点返回 None
        """

    def levelOrder(self) -> list[T]:
        """层序遍历：从上到下、从左到右，跳过空位。

        :return: 节点值的列表
        """

    def preOrder(self) -> list[T]:
        """前序遍历：根、左、右。

        :return: 节点值的列表
        """

    def inOrder(self) -> list[T]:
        """中序遍历：左、根、右。

        :return: 节点值的列表
        """

    def postOrder(self) -> list[T]:
        """后序遍历：左、右、根。

        :return: 节点值的列表
        """
