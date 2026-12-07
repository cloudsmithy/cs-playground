# 复习

第一次写得不好的，都记在这里，要复习。

- 每一条写清第一次错在哪、要记住什么，详细的错误分析和变形题在 `docs/practice/` 里。
- 复习完、能一次写对了，就在「状态」里打勾。
- 变形练习做完一道勾一道。

## 无序列表 UnorderedList（`src/data_structures/linear/unordered_list.py`）

详细的错误分析和提示：[practice/data_structures/linear/unordered_list.md](practice/data_structures/linear/unordered_list.md)

对照书复习：《Python数据结构与算法分析》的[实现无序列表：链表](https://runestone.academy/ns/books/published/pythonds/BasicDS/ImplementinganUnorderedListLinkedLists.html)一节；《Hello 算法》的[链表](https://www.hello-algo.com/chapter_array_and_linkedlist/linked_list/)一节，插入和删除节点都有一步一步的动画。

### 第一次写得不好的操作

| 操作 | 第一次错在哪 | 要记住 | 状态 |
|---|---|---|---|
| `Node.__init__` | `self.next = Node`，赋的是类本身 | 「还没有下一个」用 `None` | [ ] |
| `add` | 写成了旧头指向新节点，原来的节点全丢了；空列表会崩 | 先 `new_node.next = self.head`，再 `self.head = new_node`，顺序不能反 | [ ] |
| `append` | 循环条件写反（`is None`）；空列表没处理 | 走到尾用 `while current.next is not None`；空列表直接让新节点当头 | [ ] |
| `size` | 用了 `current.next` 当循环条件，空列表崩、结果少 1 | 数每一个节点用 `while current is not None` | [ ] |
| `index` | 循环里没往后走，死循环；找不到时返回了长度 | 每轮都 `current = current.next`；找不到在最后 `raise ValueError` | [ ] |
| `remove` | `self.head()` 当方法调；拿 `Node` 当 None 用；删成了 current 后面那个；删头没改 `self.head`；不往后走 | 边走边用 pre 记前一个，`pre.next = current.next`，pre 是 None 时改 `self.head` | [ ] 还没写对 |
| `insert` | `pos == 0` 没换头；走到 `pos` 才插，错一位；插完没 return；越界不报错 | 走到 `pos - 1`，先连 `new_node.next` 再连 `pre.next`；循环走完还没插上就 `raise IndexError` | [ ] |

### 反复出现的问题

几个操作里重复犯的错，比单个操作更值得记：

| 问题 | 出现在 | 要记住 |
|---|---|---|
| 把 `Node`（类）当成 `None` 用 | `Node.__init__`、`remove` | 「没有节点」永远是 `None`；`x is Node` 是在问「x 是不是这个类」 |
| 循环条件该用 `current` 还是 `current.next` | `append`、`size`、`remove` | 要停在最后一个节点上用 `current.next`；要走遍每个节点用 `current` |
| 循环里忘了往后走 | `index`、`remove` | 没 return 的每一轮，最后都要 `current = current.next` |
| 改头节点的情况忘了 `self.head` | `add`、`remove`、`insert` | 头节点前面没有节点，要改的是 `self.head` |
| 空列表没考虑 | `add`、`append`、`size` | 每个操作写完先想 `self.head is None` 时会怎样 |
| 初始化成 None 的属性没写类型 | `Node.__init__`、`UnorderedList.__init__` | `self.next: Node[T] \| None = None`，不然 mypy 认为它只能是 None |

### 变形练习

题目和提示见 practice 那一页，这里只记进度。

**remove：**

- [ ] 1. 用哨兵节点重写 remove
- [ ] 2. 删除所有等于 item 的元素：`removeAll(item)`
- [ ] 3. 按下标删除：`pop(pos)`
- [ ] 4. 移除链表元素（LeetCode 203）
- [ ] 5. 删除排序链表中的重复元素（LeetCode 83）
- [ ] 6. 删除链表的倒数第 N 个节点（LeetCode 19）
- [ ] 7. 递归版 remove

**insert：**

- [ ] 1. 用哨兵节点重写 insert
- [ ] 2. 和 `list.insert` 行为一致：`insertLikeList(pos, item)`
- [ ] 3. 加一个尾指针，让 append 变成 O(1)
- [ ] 4. 有序插入：`OrderedList.add`
- [ ] 5. 设计链表（LeetCode 707）
- [ ] 6. 双向链表的 insert
