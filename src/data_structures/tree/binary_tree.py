"""二叉树 BinaryTree：每个节点最多有两个子节点（左、右）的树。

树由节点和边组成，最上面的节点叫根，没有子节点的叫叶子。
二叉树规定每个节点最多两个子节点，子节点本身又是一棵二叉树，
所以很多操作可以用递归写。就像家谱，每个人往下分出最多两支。

书上用「节点与引用」表示二叉树，抽象数据类型定义的操作：

- ``BinaryTree(rootObj)``：创建一棵根节点值为 rootObj 的二叉树
- ``getLeftChild()`` / ``getRightChild()``：返回左 / 右子树，没有返回 None
- ``setRootVal(obj)``：设置根节点的值
- ``getRootVal()``：返回根节点的值
- ``insertLeft(newNode)`` / ``insertRight(newNode)``：插入一个新的左 / 右子树，
  原来的子树会挂到新节点下面

常见遍历：前序（根左右）、中序（左根右）、后序（左右根）。

常见用途：解析树（表达式求值）、文件目录、决策树、二叉堆和二叉搜索树的基础。
"""


class BinaryTree[T]:
    """二叉树：根节点存一个值，左右各挂一棵子树（可以为空）。

    T 是节点值的类型，比如 BinaryTree[str]。
    """

    def __init__(self, rootObj: T) -> None:
        """创建一棵只有根节点的二叉树。

        :param rootObj: 根节点的值
        """

    def insertLeft(self, newNode: T) -> None:
        """插入一个新的左子节点，原来的左子树挂到新节点的左边，不返回任何值。

        :param newNode: 新左子节点的值
        """

    def insertRight(self, newNode: T) -> None:
        """插入一个新的右子节点，原来的右子树挂到新节点的右边，不返回任何值。

        :param newNode: 新右子节点的值
        """

    def getLeftChild(self) -> "BinaryTree[T] | None":
        """返回左子树。

        :return: 左子树，没有返回 None
        """

    def getRightChild(self) -> "BinaryTree[T] | None":
        """返回右子树。

        :return: 右子树，没有返回 None
        """

    def setRootVal(self, obj: T) -> None:
        """设置根节点的值，不返回任何值。

        :param obj: 新的值
        """

    def getRootVal(self) -> T:
        """返回根节点的值。

        :return: 根节点的值
        """
