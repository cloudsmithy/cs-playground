# 数据结构常用操作速查

内容：

1. 第一到四部分：本仓库按《Python数据结构与算法分析》实现的 ADT，按书上章节分成线性、散列、树、图，列出每个操作返回什么；栈和队列附一段实际运行的结果。
2. 第五部分：写题时常用的 Python 内置结构：常用方法、返回值、时间复杂度、出错时抛什么。

表里的「无」指返回 `None`。本文的运行结果都是在 Python 3.13 上实际跑出来的。

## 一、线性结构（第 3 章，`src/data_structures/linear/`）

### 栈 Stack（后进先出）

| 操作 | 作用 | 返回 | 空栈时 |
|---|---|---|---|
| `Stack()` | 创建空栈 | 空栈 | |
| `push(item)` | 放到栈顶 | 无 | |
| `pop()` | 移除栈顶 | 被移除的元素 | 抛 `IndexError` |
| `peek()` | 看栈顶，不移除 | 栈顶元素 | 抛 `IndexError` |
| `isEmpty()` | 是否为空 | `bool` | |
| `size()` | 元素个数 | `int` | |

运行示例（栈内容左边是栈底，右边是栈顶）：

| 操作 | 栈内容 | 返回 |
|---|---|---|
| `s = Stack()` | `[]` | |
| `s.isEmpty()` | `[]` | `True` |
| `s.push(4)` | `[4]` | `None` |
| `s.push('dog')` | `[4, 'dog']` | `None` |
| `s.peek()` | `[4, 'dog']` | `'dog'` |
| `s.push(True)` | `[4, 'dog', True]` | `None` |
| `s.size()` | `[4, 'dog', True]` | `3` |
| `s.isEmpty()` | `[4, 'dog', True]` | `False` |
| `s.push(8.4)` | `[4, 'dog', True, 8.4]` | `None` |
| `s.pop()` | `[4, 'dog', True]` | `8.4` |
| `s.pop()` | `[4, 'dog']` | `True` |
| `s.size()` | `[4, 'dog']` | `2` |

### 队列 Queue（先进先出）

| 操作 | 作用 | 返回 | 空队列时 |
|---|---|---|---|
| `Queue()` | 创建空队列 | 空队列 | |
| `enqueue(item)` | 加到队尾 | 无 | |
| `dequeue()` | 移除队头 | 被移除的元素 | 抛 `IndexError` |
| `isEmpty()` | 是否为空 | `bool` | |
| `size()` | 元素个数 | `int` | |

运行示例（队列内容左边是队头，右边是队尾）：

| 操作 | 队列内容 | 返回 |
|---|---|---|
| `q = Queue()` | `[]` | |
| `q.isEmpty()` | `[]` | `True` |
| `q.enqueue(4)` | `[4]` | `None` |
| `q.enqueue('dog')` | `[4, 'dog']` | `None` |
| `q.enqueue(True)` | `[4, 'dog', True]` | `None` |
| `q.size()` | `[4, 'dog', True]` | `3` |
| `q.isEmpty()` | `[4, 'dog', True]` | `False` |
| `q.enqueue(8.4)` | `[4, 'dog', True, 8.4]` | `None` |
| `q.dequeue()` | `['dog', True, 8.4]` | `4` |
| `q.dequeue()` | `[True, 8.4]` | `'dog'` |
| `q.size()` | `[True, 8.4]` | `2` |

注意：我们的实现里，列表头部是队尾，所以直接打印 `q.items` 看到的顺序和上表相反。

### 双端队列 Deque（`deque.py`，接口已定，待实现）

两端都能加、都能删。

| 操作 | 作用 | 返回 |
|---|---|---|
| `Deque()` | 创建空双端队列 | 空双端队列 |
| `addFront(item)` | 加到前端 | 无 |
| `addRear(item)` | 加到后端 | 无 |
| `removeFront()` | 移除前端元素 | 被移除的元素 |
| `removeRear()` | 移除后端元素 | 被移除的元素 |
| `isEmpty()` | 是否为空 | `bool` |
| `size()` | 元素个数 | `int` |

### 无序列表 UnorderedList（`unordered_list.py`，接口已定，待实现）

| 操作 | 作用 | 返回 |
|---|---|---|
| `UnorderedList()` | 创建空列表 | 空列表 |
| `add(item)` | 加到列表头部 | 无 |
| `append(item)` | 加到列表末尾 | 无 |
| `insert(pos, item)` | 在下标 `pos` 处插入 | 无 |
| `remove(item)` | 删除第一个等于 `item` 的元素 | 无 |
| `search(item)` | 是否包含 `item` | `bool` |
| `index(item)` | `item` 的下标 | `int` |
| `pop()` | 移除最后一个元素 | 被移除的元素 |
| `pop(pos)` | 移除下标 `pos` 处的元素 | 被移除的元素 |
| `isEmpty()` | 是否为空 | `bool` |
| `size()` | 元素个数 | `int` |

### 动态数组 ArrayList（`array_list.py`，接口已定，待实现）

来自《Hello 算法》，就是 Python list 的原理：底层是固定长度的数组，装满了就扩容。

| 操作 | 作用 | 返回 | 复杂度 |
|---|---|---|---|
| `get(index)` / `set(index, item)` | 按下标读 / 写 | 元素 / 无，越界抛 `IndexError` | O(1) |
| `append(item)` | 加到末尾，满了先扩容 | 无 | 摊还 O(1) |
| `insert(index, item)` | 在下标处插入，后面的往后挪 | 无，越界抛 `IndexError` | O(n) |
| `pop()` / `pop(index)` | 移除最后一个 / 下标处的元素 | 被移除的元素，空或越界抛 `IndexError` | O(1) / O(n) |
| `size()` / `capacity()` | 元素个数 / 底层数组长度 | `int` | O(1) |
| `isEmpty()` | 是否为空 | `bool` | O(1) |
| `extendCapacity()` | 扩容 | 无 | O(n) |
| `toList()` | 复制出有效元素 | 新列表 | O(n) |

### 有序列表 OrderedList（`ordered_list.py`，接口已定，待实现）

元素按大小顺序排列，`add(item)` 会把元素放到正确位置，所以没有 `append` 和 `insert`。其余操作和无序列表一样：`remove`、`search`、`index`、`pop`、`pop(pos)`、`isEmpty`、`size`。
因为有序，`search` 遇到比目标大的元素就能提前停下。

书上假设 `remove`、`index` 要找的元素一定存在。本仓库约定找不到时和 `list.remove`、`list.index` 一样抛 `ValueError`。

## 二、散列（第 5 章，`src/data_structures/hashing/`）

### 散列表 HashTable（`hash_table.py`，接口已定，待实现）

实现的是映射（Map）ADT。

| 操作 | 作用 | 返回 |
|---|---|---|
| `HashTable()` | 创建空映射 | 空映射 |
| `put(key, val)` / `t[key] = val` | 加入键值对，键已存在就替换 | 无 |
| `get(key)` / `t[key]` | 取值 | 值，键不存在返回 `None` |
| `del t[key]` | 删除键值对 | 无，键不存在抛 `KeyError` |
| `len(t)` | 键值对数目 | `int` |
| `key in t` | 是否有这个键 | `bool` |

## 三、树（第 6 章，`src/data_structures/tree/`）

### 二叉树 BinaryTree（`binary_tree.py`，接口已定，待实现）

| 操作 | 作用 | 返回 |
|---|---|---|
| `BinaryTree(rootObj)` | 创建只有根节点的树 | 二叉树 |
| `insertLeft(newNode)` / `insertRight(newNode)` | 插入新的左 / 右子节点，原子树挂到新节点下 | 无 |
| `getLeftChild()` / `getRightChild()` | 左 / 右子树 | 子树，没有返回 `None` |
| `setRootVal(obj)` | 设置根节点的值 | 无 |
| `getRootVal()` | 根节点的值 | 值 |

### 二叉堆 BinaryHeap（`binary_heap.py`，接口已定，待实现）

最小堆，根是最小值。

| 操作 | 作用 | 返回 | 复杂度 |
|---|---|---|---|
| `BinaryHeap()` | 创建空堆 | 空堆 | |
| `insert(k)` | 加入元素 | 无 | O(log n) |
| `findMin()` | 看最小值，不移除 | 最小元素，空堆抛 `IndexError` | O(1) |
| `delMin()` | 移除最小值 | 被移除的最小元素，空堆抛 `IndexError` | O(log n) |
| `buildHeap(alist)` | 用列表一次性建堆 | 无 | O(n) |
| `isEmpty()` / `size()` | 是否为空 / 元素个数 | `bool` / `int` | O(1) |

### 二叉搜索树 BinarySearchTree（`binary_search_tree.py`，接口已定，待实现）

也实现映射（Map）ADT，操作和返回值跟散列表一样：`put`、`get`、`t[key]`、`del t[key]`、`len(t)`、`key in t`。
区别在于键是有序的：中序遍历得到从小到大的键。平衡时各操作 O(log n)，退化成链时 O(n)。

节点类 `TreeNode` 存键、值和左右子节点、父节点，辅助方法有 `hasLeftChild`、`hasRightChild`、`isLeftChild`、`isRightChild`、`isRoot`、`isLeaf`、`hasAnyChildren`、`hasBothChildren`、`replaceNodeData`，都返回 `bool`（最后一个返回无）。

### 二叉树的数组表示 ArrayBinaryTree（`array_binary_tree.py`，接口已定，待实现）

来自《Hello 算法》。按层序存进列表，空位置是 None；下标 i 的左子在 2i + 1，右子在 2i + 2，父在 (i - 1) // 2。

| 操作 | 作用 | 返回 |
|---|---|---|
| `ArrayBinaryTree(arr)` | 用层序列表创建 | 二叉树 |
| `val(i)` | 下标 i 的值 | 值，越界或空位返回 `None` |
| `left(i)` / `right(i)` / `parent(i)` | 左子 / 右子 / 父的下标 | 下标，没有返回 `None` |
| `levelOrder()` / `preOrder()` / `inOrder()` / `postOrder()` | 四种遍历 | 值的列表，跳过空位 |
| `size()` | 列表长度（含空位） | `int` |

### AVL 树 AVLTree（`avl_tree.py`，接口已定，待实现）

二叉搜索树的子类，接口完全一样。区别是 `put` 和 `del t[key]` 之后会通过旋转保持平衡，所以各操作最坏也是 O(log n)。
平衡用的内部方法：`updateBalance(node)`、`rotateLeft(rotRoot)`、`rotateRight(rotRoot)`、`rebalance(node)`，都返回无。

## 四、图（第 7 章，`src/data_structures/graph/`）

### 图 Graph / 顶点 Vertex（`graph.py`，接口已定，待实现）

| 操作 | 作用 | 返回 |
|---|---|---|
| `Graph()` | 创建空图 | 空图 |
| `addVertex(key)` | 加入顶点 | 新建的顶点 `Vertex` |
| `addEdge(f, t)` / `addEdge(f, t, weight)` | 加入有向边，顶点不存在会先加入 | 无 |
| `getVertex(key)` | 按键找顶点 | `Vertex`，没有返回 `None` |
| `getVertices()` | 所有顶点 | 顶点键的列表 |
| `key in g` | 是否有这个顶点 | `bool` |
| `v.addNeighbor(nbr, weight)` | 加一条到 `nbr` 的边 | 无 |
| `v.getConnections()` | 所有邻居 | 邻居顶点的列表 |
| `v.getId()` | 顶点的键 | 键 |
| `v.getWeight(nbr)` | 到 `nbr` 的边的权重 | 权重 |

## 五、Python 内置结构（写题常用）

### list：动态数组，也常拿来当栈

| 操作 | 返回 | 复杂度 | 出错时 |
|---|---|---|---|
| `lst.append(x)` | 无 | 摊还 O(1) | |
| `lst.pop()` | 被移除的最后一个元素 | O(1) | 空列表抛 `IndexError` |
| `lst.pop(0)` / `lst.insert(0, x)` | 被移除的元素 / 无 | O(n) | |
| `lst[i]` / `lst[-1]` | 元素 | O(1) | 越界抛 `IndexError` |
| `x in lst` | `bool` | O(n) | |
| `lst.index(x)` | 第一个 `x` 的下标 | O(n) | 不存在抛 `ValueError` |
| `lst.remove(x)` | 无 | O(n) | 不存在抛 `ValueError` |
| `lst.sort()` | **无**，原地排序 | O(n log n) | |
| `sorted(lst)` | 排好序的**新**列表 | O(n log n) | |
| `lst.reverse()` | **无**，原地反转 | O(n) | |
| `len(lst)` | `int` | O(1) | |

### dict：哈希表

| 操作 | 返回 | 复杂度 | 出错时 |
|---|---|---|---|
| `d[k]` | 值 | 平均 O(1) | 不存在抛 `KeyError` |
| `d.get(k)` | 值，不存在返回 `None` | 平均 O(1) | 不抛异常 |
| `d.get(k, 0)` | 值，不存在返回 `0` | 平均 O(1) | |
| `d[k] = v` | 无 | 平均 O(1) | |
| `k in d` | `bool` | 平均 O(1) | |
| `d.pop(k)` | 被删掉的值 | 平均 O(1) | 不存在抛 `KeyError` |
| `d.setdefault(k, [])` | 已有就返回已有的值，没有就存入 `[]` 并返回它 | 平均 O(1) | |
| `d.items()` / `keys()` / `values()` | 视图，可以直接遍历 | O(1) | |

### set：哈希集合

| 操作 | 返回 | 复杂度 | 出错时 |
|---|---|---|---|
| `s.add(x)` | 无 | 平均 O(1) | |
| `x in s` | `bool` | 平均 O(1) | |
| `s.remove(x)` | 无 | 平均 O(1) | 不存在抛 `KeyError` |
| `s.discard(x)` | 无 | 平均 O(1) | 不存在也不报错 |
| `s.pop()` | **任意**一个元素 | 平均 O(1) | 空集合抛 `KeyError` |
| `a & b` / `a \| b` / `a - b` | 交集 / 并集 / 差集，新集合 | O(len) | |

### collections.deque：双端队列，当队列用

| 操作 | 返回 | 复杂度 | 出错时 |
|---|---|---|---|
| `dq.append(x)` / `dq.appendleft(x)` | 无 | O(1) | |
| `dq.pop()` / `dq.popleft()` | 被移除的元素 | O(1) | 空的抛 `IndexError` |
| `dq[0]` / `dq[-1]` | 两端元素 | O(1) | 空的抛 `IndexError` |
| `dq[i]` | 中间元素 | O(n) | |
| `deque(maxlen=3)` | 定长队列，满了从另一端挤掉旧元素 | | |

内部实现见 [further-reading/data_structures/linear/queue.md](further-reading/data_structures/linear/queue.md)。

### heapq：最小堆（在普通 list 上操作）

| 操作 | 返回 | 复杂度 | 出错时 |
|---|---|---|---|
| `heapq.heapify(lst)` | **无**，原地变成堆 | O(n) | |
| `heapq.heappush(h, x)` | 无 | O(log n) | |
| `heapq.heappop(h)` | 最小的元素 | O(log n) | 空堆抛 `IndexError` |
| `h[0]` | 最小的元素，不移除 | O(1) | |
| `heapq.nsmallest(k, xs)` / `nlargest` | 最小 / 最大的 k 个，新列表 | O(n log k) | |

只有最小堆。要最大堆，把数取负再放进去：`heappush(h, -x)`，取出来再取负。

### collections.Counter / defaultdict

| 操作 | 返回 |
|---|---|
| `Counter("abca")` | `Counter({'a': 2, 'b': 1, 'c': 1})` |
| `c['z']`（不存在的键） | `0`，不抛 `KeyError` |
| `c.most_common(1)` | `[('a', 2)]` |
| `defaultdict(list)` 后 `dd['k'].append(1)` | 不存在的键自动建一个空列表，结果 `{'k': [1]}` |

## 六、容易踩的坑

- **原地修改的方法返回 None**：`lst.sort()`、`lst.reverse()`、`lst.append(x)`、`heapq.heapify(h)` 都返回 `None`。`lst = lst.sort()` 会把列表弄丢，要拿新列表用 `sorted(lst)`。
- **取元素的方法返回元素**：`pop()`、`dequeue()`、`heappop()` 返回被取出的那个元素，不是剩下的结构。
- **找不到时的行为不一样**：`d[k]`、`s.remove(x)` 抛 `KeyError`；`lst.remove(x)`、`lst.index(x)` 抛 `ValueError`；`d.get(k)`、`s.discard(x)`、`Counter` 不报错。
- **空结构上取元素**：`list.pop()`、`deque.popleft()`、`heappop()` 抛 `IndexError`，`set.pop()` 抛 `KeyError`。
- **用 list 当队列**：`pop(0)` 是 O(n)，数据量大就用 `deque.popleft()`。
- **`set.pop()` 不保证取哪个**：不要依赖它的顺序。

## 参考

- 《Python数据结构与算法分析》在线版：[https://runestone.academy/ns/books/published/pythonds/](https://runestone.academy/ns/books/published/pythonds/index.html)
- 《Hello 算法》：[https://www.hello-algo.com](https://www.hello-algo.com)，每种数据结构都有图解和复杂度分析
- Python 官方文档：[数据结构教程](https://docs.python.org/3/tutorial/datastructures.html)
- Python 官方文档：[collections](https://docs.python.org/3/library/collections.html)、[heapq](https://docs.python.org/3/library/heapq.html)
- Python 官方 wiki：[TimeComplexity](https://wiki.python.org/moin/TimeComplexity)
