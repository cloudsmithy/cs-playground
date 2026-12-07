# 拓展阅读：队列 Queue —— collections.deque 是怎么实现的，和我们手写的 Queue 差在哪

本仓库的 `Queue`、`Stack` 按《Python数据结构与算法分析》第 3 章的写法，底层用 Python `list`。
标准库里真正拿来当队列用的是 `collections.deque`，`queue.Queue` 内部存数据用的也是它。
这篇讲 deque 的内部结构，再逐项对比我们手写的 Queue。

以下说的都是 CPython 3.13，源码在 `Modules/_collectionsmodule.c`。

## 一、deque 的内部结构：分块的双向链表

```
        leftblock                                 rightblock
     ┌──────────────┐     ┌──────────────┐     ┌──────────────┐
NULL ◄┤ 64 个槽位     ├◄───►┤ 64 个槽位     ├◄───►┤ 64 个槽位     ├► NULL
     └──────────────┘     └──────────────┘     └──────────────┘
          ▲ leftindex                                 ▲ rightindex
```

- 每个块（block）是一个能放 64 个元素指针的数组（`BLOCKLEN = 64`），外加指向左右相邻块的两个指针。
- deque 对象本身只记 4 样东西：最左块、最右块，以及两端在各自块里用到的下标 `leftindex` / `rightindex`。
- 空 deque 也会先分配一个块，并且从块的中间开始用，这样往左、往右都有空位。

### 两端操作为什么都是 O(1)

| 操作 | 做了什么 |
|---|---|
| `append(x)` | 最右块还有空位就 `rightindex += 1` 放进去；满了就新分配一个块接到右边 |
| `popleft()` | 取出 `leftblock[leftindex]`，`leftindex += 1`；块取空了就释放它，最左块换成下一个块 |
| `appendleft(x)` / `pop()` | 和上面对称 |

全程不需要挪动其他元素。

### 为什么分块，而不是一个元素一个节点

- **分配次数少**：每 64 个元素才分配一次内存；每个 deque 还会缓存最多 16 个用完的空块，下次直接复用。
- **省内存**：每 64 个元素才多出两个链接指针，普通链表是每个元素都要两个。
- **缓存友好**：同一块里的元素在内存中是连续的。
- **不用整体搬家**：list 是一整块连续数组，装满了要重新分配更大的数组并把所有元素复制过去；deque 只是多接一个块。

### 代价

- 按下标访问 `d[i]` 是 O(n)：要从近的那一端一块一块走过去（`d[0]`、`d[-1]` 是 O(1)）。
- 在中间 `insert` / `del` 也是 O(n)。
- 空 deque 也要占一个块：在 3.13 上 `sys.getsizeof(deque())` 是 760 字节，`sys.getsizeof([])` 是 56 字节。

## 二、我们的 Queue 和 deque 差在哪

书上的 `Queue` 把列表头部（下标 0）当队尾、末尾当队头：`enqueue` 用 `insert(0, item)`，`dequeue` 用 `pop()`。

| 方面 | 手写 Queue（list，书上写法） | `collections.deque` |
|---|---|---|
| 底层结构 | 一整块连续数组 | 64 槽位的块串成双向链表 |
| 入队 | `insert(0, x)`，O(n)，要把所有元素往后挪一位 | `append`，O(1) |
| 出队 | `pop()`，O(1) | `popleft`，O(1) |
| 反过来定头尾 | `append` O(1)，但出队变成 `pop(0)` O(n) | 没有这个问题 |
| 扩容 | 满了重新分配、整体复制（摊还 O(1)） | 加一个块，不复制 |
| 下标访问 | O(1)，但队列 ADT 本来也不提供 | O(n) |
| 实现语言 | Python，每次操作都多一层方法调用 | C，直接操作内存 |
| 额外功能 | 只有 ADT 的 5 个操作 | 双端操作、`maxlen`（满了自动挤掉另一端）、`rotate`、`extend` 等 |
| Python 协议 | 没实现 `__len__`、`__bool__`、`__iter__`、`__repr__`，所以 `len(q)`、`if q:`、`for x in q`、`print(q)` 都不好用 | 都支持 |
| 封装 | `self.items` 是公开属性，外面能直接改 | 内部结构在 C 里，外面碰不到 |
| 线程安全 | 没有保证 | 两端的 append / pop 是线程安全的 |

一句话：书上的写法用来理解 FIFO 足够，但 list 只有一端是 O(1)，注定有一个操作是 O(n)；deque 靠分块链表让两端都是 O(1)。

### 顺带：queue.Queue 又是什么

`queue.Queue` 是给多线程用的：内部用 `deque` 存数据，外面加锁和条件变量，提供 `put` / `get`、阻塞等待、`maxsize` 上限和 `task_done` / `join`。
单线程里当普通队列用它是大材小用，直接用 deque 就行。

手写 Stack 和直接用 list 的对比，以及 list 本身的实现，见 [stack.md](stack.md)。

## 想自己动手的话

- 给 `Queue` 加上 `__len__`、`__bool__`、`__iter__`、`__repr__`，体会 Python 协议怎么让自定义结构用起来像内置类型。
- 用两个栈实现一个队列（摊还 O(1)），或者用循环数组实现队列，都是常见练习。
- 用 `timeit` 比较手写 Queue 和 deque 在 1 万、10 万个元素时入队出队的耗时。

## 参考

- 《Python数据结构与算法分析》：[用 Python 实现队列](https://runestone.academy/ns/books/published/pythonds/BasicDS/ImplementingaQueueinPython.html)
- 《Hello 算法》：[队列](https://www.hello-algo.com/chapter_stack_and_queue/queue/)、[双向队列](https://www.hello-algo.com/chapter_stack_and_queue/deque/)
- Python 官方文档：[collections.deque](https://docs.python.org/3/library/collections.html#collections.deque)
- Python 官方文档：[queue — 同步队列](https://docs.python.org/3/library/queue.html)
- CPython 源码：[Modules/_collectionsmodule.c](https://github.com/python/cpython/blob/3.13/Modules/_collectionsmodule.c)
- Python 官方 wiki：[TimeComplexity](https://wiki.python.org/moin/TimeComplexity)
