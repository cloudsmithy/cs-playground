"""AVL 树 AVLTree：自动保持平衡的二叉搜索树。

普通二叉搜索树按顺序插入 1、2、3、4…… 会退化成一条链，查找变成 O(n)。
AVL 树给每个节点记一个平衡因子（左子树高度减右子树高度），
插入或删除后只要某个节点的平衡因子超出 -1 到 1，就通过左旋、右旋把树调回平衡，
所以树高始终是 O(log n)，查找、插入、删除最坏也是 O(log n)。
就像挑担子，一边重了就挪一挪，让两边一直差不多重。

接口和二叉搜索树完全一样（映射 ADT），区别只在 put 和删除之后会做平衡调整：

- ``put(key, val)`` / ``tree[key] = val``：加入键值对，
  然后沿路往上更新平衡因子，必要时旋转
- ``del tree[key]``：删除键值对，然后同样做平衡调整
- ``get``、``len``、``in`` 直接沿用二叉搜索树

旋转的四种情况：左左（右旋）、右右（左旋）、左右（先左旋再右旋）、右左（先右旋再左旋）。

常见用途：需要稳定 O(log n) 的有序映射，比如内存数据库的索引。
标准库没有平衡树，实际项目里常用红黑树（插入删除时旋转更少）。

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》6.16 Balanced Binary Search Trees
  https://runestone.academy/ns/books/published/pythonds/Trees/BalancedBinarySearchTrees.html
- 《Python数据结构与算法分析》6.18 AVL Tree Implementation
  https://runestone.academy/ns/books/published/pythonds/Trees/AVLTreeImplementation.html
- 《Hello 算法》7.5 AVL 树
  https://www.hello-algo.com/chapter_tree/avl_tree/
"""

from data_structures.tree.binary_search_tree import BinarySearchTree


class AVLTree(BinarySearchTree):
    """AVL 树：在二叉搜索树的基础上，插入和删除后自动旋转保持平衡。"""

    def put(self, key, val):
        """加入一个键值对，键已存在就用新值替换，然后做平衡调整，不返回任何值。

        :param key: 键
        :param val: 值
        """

    def __delitem__(self, key):
        """支持 ``del tree[key]`` 删除键值对，然后做平衡调整。

        :param key: 要删除的键
        :raises KeyError: 键不存在时
        """

    def updateBalance(self, node):
        """新节点插入后，从它开始往上更新各祖先的平衡因子，遇到失衡就调用 rebalance。

        平衡因子 = 左子树高度 - 右子树高度，存在节点上（书上叫 ``balanceFactor``），
        取值超出 -1 到 1 就算失衡。不返回任何值。

        :param node: 刚插入的节点
        """

    def rotateLeft(self, rotRoot):
        """以 rotRoot 为根左旋：它的右子节点升上来当新根，并更新两者的平衡因子。

        用于右子树太高的情况。不返回任何值。

        :param rotRoot: 旋转前子树的根
        """

    def rotateRight(self, rotRoot):
        """以 rotRoot 为根右旋：它的左子节点升上来当新根，并更新两者的平衡因子。

        用于左子树太高的情况。不返回任何值。

        :param rotRoot: 旋转前子树的根
        """

    def rebalance(self, node):
        """让失衡的 node 重新平衡，不返回任何值。

        右重时：右子节点左重就先对它右旋，再对 node 左旋；否则直接左旋。
        左重时：左子节点右重就先对它左旋，再对 node 右旋；否则直接右旋。

        :param node: 失衡的节点
        """
