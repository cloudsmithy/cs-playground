# 多加练习：无序列表（链表）

`UnorderedList` 的 remove 和 insert 第一次写得不好，要复习。

只有题目和提示，不给答案。每道题写完都用测试验证，参考 `tests/data_structures/linear/test_unordered_list.py` 的写法。

- [remove：按值删除](#remove按值删除)
- [insert：按下标插入](#insert按下标插入)
- [remove 和 insert 的共同点](#remove-和-insert-的共同点)

# remove：按值删除

## 一、第一次写错的地方

| 错误写法 | 问题 | 正确思路 |
|---|---|---|
| `current = self.head()` | `head` 是属性不是方法，加括号会报 `TypeError: 'Node' object is not callable` | `current = self.head` |
| `current is Node`、`pre is Node` | 和 `Node` 这个类比较，实例永远不是类，条件永远不成立 | 「没有节点」用 `None` 表示：`current is None` |
| `pre = Node(Node)` | 建了一个存着 `Node` 类的节点，不是「还没有前一个节点」 | `pre: Node[T] \| None = None` |
| 只看 `current.next.data` | 头节点本身从来没被检查，删不掉第一个元素 | 看 `current.data`，用 `pre` 记住前一个 |
| `current.next.data` 不判断 None | 走到尾节点时 `current.next` 是 None，报 `AttributeError` | 循环条件和取值要对得上 |
| `current.next = current.next.next` | 删的是 current **后面**那个，不是 current 自己 | `pre.next = current.next` |
| 删头节点时没改 `self.head` | 头节点还挂在列表上 | `pre is None` 时 `self.head = current.next` |
| 循环里没有往后走 | 第一个元素不是目标就死循环 | 末尾 `pre = current`、`current = current.next` |

### 写之前先想清楚这三件事

1. **要改的是谁的 `next`？** 删 current，改的是**前一个节点**的 `next`；没有前一个（current 是头），改的是 `self.head`。
2. **循环条件管的是谁？** `while current is not None` 能保证 `current.xxx` 不出错，但保证不了 `current.next.xxx`。
3. **每一轮都往后走了吗？** 没 return 的分支，最后都要走到下一个节点。

### 自检清单

写完先在纸上画一遍，再跑测试：

- [ ] 空列表
- [ ] 只有一个元素，删掉它
- [ ] 删头、删中间、删尾、删倒数第二个
- [ ] 有重复，只删第一个
- [ ] 找不到：抛 `ValueError`，列表不变
- [ ] 元素是 None、0、`""` 这类假值

## 二、变形练习

从易到难。前三道在本仓库的 `UnorderedList` 上做，后面几道是 LeetCode 上的经典题，可以放进 `src/problems/`。

### 1. 用哨兵节点重写 remove

先建一个假的头节点 `dummy`，让 `dummy.next = self.head`，这样删头节点就不用单独判断了。

- 提示：从 `dummy` 开始走，看 `current.next.data`；最后别忘了 `self.head = dummy.next`。
- 想一想：`dummy` 的值存什么？类型怎么标才能让 mypy 不报错？
- 验证：现有的 remove 测试应该全部照样通过。

### 2. 删除所有等于 item 的元素：`removeAll(item)`

和 `remove` 不同，要把所有等于 item 的都删掉，找不到不报错，返回删掉的个数。

- 提示：删掉一个以后，**不要**把 pre 往后挪，因为 current 的下一个可能还要删。
- 要测的情况：`[1, 1, 1]`、`[1, 2, 1]`、`[2, 1, 1]`（连续的重复在头上）、`[]`。

### 3. 按下标删除：`pop(pos)`

本仓库 `UnorderedList.pop` 已经定好了接口：不传 pos 删最后一个，传了删指定下标，越界抛 `IndexError`。

- 提示：和 remove 的区别只在「怎么找到要删的节点」：一个比值，一个数步数。
- 想一想：`pop()` 删最后一个，为什么链表上是 O(n)，Python list 上却是 O(1)？

### 4. 移除链表元素（LeetCode 203）

给链表头节点和一个值，删掉所有等于这个值的节点，返回新的头。是第 2 题的函数版。

- 提示：哨兵节点在这里最好用。

### 5. 删除排序链表中的重复元素（LeetCode 83）

链表已经排好序，删掉重复的，让每个值只出现一次。

- 提示：重复的一定挨在一起，比较 `current.data` 和 `current.next.data` 就行。
- 想一想：为什么这题可以不用 pre？

### 6. 删除链表的倒数第 N 个节点（LeetCode 19）

只遍历一次，删掉倒数第 n 个。

- 提示：快慢指针。快指针先走 n 步，然后两个一起走，快指针到尾时，慢指针正好停在要删的节点前面。
- 要测的情况：删的正好是头节点（n 等于长度）。

### 7. 递归版 remove

不用循环，用递归删除第一个等于 item 的节点：函数返回「删完之后的那段链表的头」。

- 提示：`node.next = 递归处理(node.next)`。基本情况是 node 为 None。
- 想一想：1000 个元素的列表会怎样？Python 默认的递归深度上限是多少？

# insert：按下标插入

## 一、第一次写错的地方

用 `['a', 'b', 'c']` 跑出来的结果：

| 错误写法 | 跑出来的结果 | 问题 | 正确思路 |
|---|---|---|---|
| `pos == 0` 时只写了 `new_node.next = self.head` | `insert(0, 'X')` 得到 `['a', 'b', 'c']`，X 丢了 | 头没换，新节点没挂上去 | 再加 `self.head = new_node`；`pos == 0` 就是 `add` |
| 走到 `cnt == pos` 再插 | `insert(1, 'X')` 得到 `['a', 'b', 'X', 'c']` | 挂在下标 pos 的**后面**，往后错了一位 | 走到 `cnt == pos - 1`，挂在它后面 |
| 插完没 `return` | 结果对，但会接着把后面的节点白走一遍 | 多余的遍历，也容易引出别的 bug | 插完立刻 `return` |
| 循环走完什么都不做 | `insert(3, 'X')` 和 `insert(9, 'X')` 都静静结束，列表不变 | 插到末尾的情况被漏掉，越界也不报错 | `pos == size` 时正好挂在尾节点后面；循环走完还没插上就抛 `IndexError` |

### 写之前先想清楚这三件事

1. **新节点挂在谁后面？** 插到下标 pos，挂在下标 `pos - 1` 那个节点后面；pos 是 0 就没有前一个，改的是 `self.head`。
2. **先连哪根线？** 先 `new_node.next = pre.next`，再 `pre.next = new_node`。反过来的话，`pre` 原来的下一个就找不到了。
3. **哪些 pos 合法？** 0 到 `size()`（含）。`size()` 表示插到末尾，等于 `append`；更大或负数就越界。

### 自检清单

- [ ] 空列表 `insert(0)`，得到一个元素
- [ ] 空列表 `insert(1)`，抛 `IndexError`
- [ ] 插到头（0）、中间、末尾（`size()`）
- [ ] `size()` + 1 和负数，抛 `IndexError`，列表不变
- [ ] 插完 `size()` 加一，`index` 能找到新元素，后面元素的下标都加一
- [ ] 连续插几次，顺序都对

## 二、变形练习

### 1. 用哨兵节点重写 insert

和 remove 的第 1 题一样，用 `dummy` 指向头，`pos == 0` 就不用单独处理。

- 提示：从 `dummy` 出发走 pos 步，停下的就是要挂在它后面的节点。最后 `self.head = dummy.next`。

### 2. 和 `list.insert` 行为一致

Python 内置的 `list.insert` 从不报错：`pos` 太大就插到末尾，负数从后往前数（`['a', 'b', 'c'].insert(-1, 'X')` 得到 `['a', 'b', 'X', 'c']`）。写一个 `insertLikeList(pos, item)` 做到一样。

- 提示：先把负数换算成 `size() + pos`，再把结果夹到 `0` 到 `size()` 之间。
- 验证：随便造几组数据和 pos，结果和 `list.insert` 对比，像 remove 测试里的 `test_remove_matches_builtin_list` 那样。

### 3. 加一个尾指针，让 append 变成 O(1)

给 `UnorderedList` 多存一个 `self.tail`，指向最后一个节点。

- 提示：难的不是 append，是**所有**会改到尾巴的操作都要同步更新：`add` 到空列表、`insert` 到末尾、`remove` 删掉尾节点、`pop()`。
- 想一想：remove 删掉尾节点时，新的尾是谁？单向链表能直接找到它吗？

### 4. 有序插入：`OrderedList.add`

在有序列表里插入，不给下标，自己找位置：放在第一个比它大的元素前面。

- 提示：一边走一边记 pre，遇到 `current.data > item` 就停。停在头上、停在中间、走到尾都要对。
- 这就是本仓库 `ordered_list.py` 的 `add`，写完可以直接用上。

### 5. 设计链表（LeetCode 707）

自己从零实现一个链表类，支持 `get`、`addAtHead`、`addAtTail`、`addAtIndex`、`deleteAtIndex`。`addAtIndex` 就是 insert，`deleteAtIndex` 就是 `pop(pos)`。

- 提示：先把 insert 和 remove 都写对，这题就是把它们组合起来。注意题目对越界的要求和本仓库不一样：越界时什么都不做，不抛异常。

### 6. 双向链表的 insert

每个节点多一个 `prev` 指向前一个节点。插入时要改 4 根线：新节点的 `prev`、`next`，前一个节点的 `next`，后一个节点的 `prev`。

- 想一想：插到末尾时后一个节点是 None，哪根线不用改？双向链表的 remove 还需要 pre 吗？

# remove 和 insert 的共同点

两个操作最难的地方是同一件事：**找到前一个节点**。

| | remove(item) | insert(pos, item) |
|---|---|---|
| 怎么找前一个 | 边走边用 pre 记住上一个，找到 current 时 pre 就是它前一个 | 直接走到下标 `pos - 1` |
| 没有前一个时 | 删的是头：`self.head = current.next` | 插在头：`new_node.next = self.head`，`self.head = new_node` |
| 改哪根线 | `pre.next = current.next` | 先 `new_node.next = pre.next`，再 `pre.next = new_node` |
| 找不到 / 越界 | 抛 `ValueError` | 抛 `IndexError` |

单向链表只能往后走，所以凡是要「改前一个节点」的操作，都要提前记住它，或者用哨兵节点把「头节点」也变成「有前一个」的普通情况。

## 参考

- 《Python数据结构与算法分析》：[实现无序列表：链表](https://runestone.academy/ns/books/published/pythonds/BasicDS/ImplementinganUnorderedListLinkedLists.html)
- 《Hello 算法》：[链表](https://www.hello-algo.com/chapter_array_and_linkedlist/linked_list/)，有插入、删除节点的图解，复习 remove 和 insert 时可以对照着看
- LeetCode：[203. 移除链表元素](https://leetcode.cn/problems/remove-linked-list-elements/)
- LeetCode：[83. 删除排序链表中的重复元素](https://leetcode.cn/problems/remove-duplicates-from-sorted-list/)
- LeetCode：[19. 删除链表的倒数第 N 个结点](https://leetcode.cn/problems/remove-nth-node-from-end-of-list/)
- LeetCode：[707. 设计链表](https://leetcode.cn/problems/design-linked-list/)
- Python 官方文档：[list.insert](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists)
