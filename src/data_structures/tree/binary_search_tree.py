"""二叉搜索树 BinarySearchTree：左边都比根小、右边都比根大的二叉树。

对每个节点，左子树里所有的键都比它小，右子树里所有的键都比它大。
查找时每次和当前节点比较，决定往左还是往右走，一次排除一半，
树比较平衡时查找、插入、删除都是 O(log n)；最坏情况（退化成一条链）是 O(n)。
就像猜数字游戏，每次猜中间，根据「大了 / 小了」排除一半。

它也实现映射（Map）抽象数据类型：

- ``BinarySearchTree()``：创建一棵空树
- ``put(key, val)``：加入键值对，键已存在就替换旧值，不返回值
- ``get(key)``：返回键对应的值，键不存在返回 None
- ``del tree[key]``：删除键值对
- ``len(tree)``：键值对的数目
- ``key in tree``：是否有这个键，返回布尔值

中序遍历二叉搜索树，得到的键就是从小到大排好序的。

常见用途：有序映射、范围查询、数据库索引（B 树是它的推广）、
AVL 树和红黑树等平衡树的基础。

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》6.13 Search Tree Operations
  https://runestone.academy/ns/books/published/pythonds/Trees/SearchTreeOperations.html
- 《Python数据结构与算法分析》6.14 Search Tree Implementation
  https://runestone.academy/ns/books/published/pythonds/Trees/SearchTreeImplementation.html
- 《Hello 算法》7.4 二叉搜索树
  https://www.hello-algo.com/chapter_tree/binary_search_tree/
"""


class TreeNode:
    """二叉搜索树的节点：存键、值，以及左子节点、右子节点和父节点的引用。

    有父节点的引用，删除节点和 AVL 树旋转时才能往上走。
    """

    def __init__(
        self,
        key,
        val,
        left=None,
        right=None,
        parent=None,
    ):
        """创建一个节点。

        :param key: 键
        :param val: 值
        :param left: 左子节点，默认没有
        :param right: 右子节点，默认没有
        :param parent: 父节点，默认没有（即根节点）
        """

    def hasLeftChild(self):
        """是否有左子节点。

        :return: 布尔值
        """

    def hasRightChild(self):
        """是否有右子节点。

        :return: 布尔值
        """

    def isLeftChild(self):
        """自己是不是父节点的左子节点。

        :return: 布尔值，根节点返回 False
        """

    def isRightChild(self):
        """自己是不是父节点的右子节点。

        :return: 布尔值，根节点返回 False
        """

    def isRoot(self):
        """是不是根节点（没有父节点）。

        :return: 布尔值
        """

    def isLeaf(self):
        """是不是叶子节点（没有子节点）。

        :return: 布尔值
        """

    def hasAnyChildren(self):
        """是否至少有一个子节点。

        :return: 布尔值
        """

    def hasBothChildren(self):
        """是否左右子节点都有。

        :return: 布尔值
        """

    def replaceNodeData(
        self,
        key,
        value,
        lc,
        rc,
    ):
        """整体替换节点的键、值和左右子节点，并把新子节点的父节点指向自己，不返回任何值。

        :param key: 新的键
        :param value: 新的值
        :param lc: 新的左子节点
        :param rc: 新的右子节点
        """


class BinarySearchTree:
    """二叉搜索树：按键的大小组织节点，实现映射 ADT。

    键之间要能用 ``<`` 比较大小。
    """

    def __init__(self):
        """创建一棵空的二叉搜索树。"""

    def put(self, key, val):
        """加入一个键值对，键已存在就用新值替换，不返回任何值。

        :param key: 键
        :param val: 值
        """

    def get(self, key):
        """返回键对应的值。

        :param key: 要查找的键
        :return: 键对应的值，键不存在返回 None
        """

    def __getitem__(self, key):
        """支持 ``tree[key]`` 取值，和 ``get`` 一样。

        :param key: 要查找的键
        :return: 键对应的值，键不存在返回 None
        """

    def __setitem__(self, key, val):
        """支持 ``tree[key] = val`` 赋值，和 ``put`` 一样。

        :param key: 键
        :param val: 值
        """

    def __delitem__(self, key):
        """支持 ``del tree[key]`` 删除键值对。

        :param key: 要删除的键
        :raises KeyError: 键不存在时
        """

    def __len__(self):
        """支持 ``len(tree)``，返回键值对的数目。

        :return: 整数，键值对数目
        """

    def __contains__(self, key):
        """支持 ``key in tree``，检查是否有这个键。

        :param key: 要检查的键
        :return: 布尔值，有返回 True，否则返回 False
        """
