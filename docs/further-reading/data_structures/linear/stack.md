# 拓展阅读：栈 Stack —— Python 里栈实际怎么用，list 是怎么实现的，和我们手写的 Stack 差在哪

本仓库的 `Stack` 按《Python数据结构与算法分析》第 3 章的写法，包了一个 Python `list`，列表末尾当栈顶。
Python 里实际写代码时一般不单独写栈类，直接拿 list 当栈：`append` 入栈，`pop` 出栈，`lst[-1]` 看栈顶。
所以要看「真实的栈」，看的其实就是 list 的实现。

以下说的都是 CPython 3.13，源码在 `Objects/listobject.c`。

## 一、list 的内部结构：动态数组

```
PyListObject
┌────────────┐      ┌────┬────┬────┬────┬────┬────┬────┬────┐
│ ob_size  5 │      │ p0 │ p1 │ p2 │ p3 │ p4 │    │    │    │
│ allocated 8│ ───► └────┴────┴────┴────┴────┴────┴────┴────┘
│ ob_item    │        已用 5 个                    预留 3 个
└────────────┘
```

- list 对象里有一个指针数组 `ob_item`，每个槽位存一个指向元素对象的指针，元素本身不在数组里。
- `ob_size` 是当前元素个数（`len()` 直接读它，O(1)），`allocated` 是数组实际分配了多少槽位。
- 数组是一整块连续内存，所以 `lst[i]` 是 O(1)：直接按下标算地址。

### 预留空间（over-allocation）

数组装满时，CPython 不是只多要 1 个槽位，而是多要大约 1/8，再加一点常数。在 3.13 上实测，连续 `append` 时容量这样增长：

```
元素个数：1   5   9   17  25  33  41  53  65
扩容到：  4   8   16  24  32  40  52  64  76
```

扩容时要分配一块更大的内存，并把所有指针复制过去，这一次是 O(n)。
但扩容越来越少，平均摊到每次 `append` 上是 O(1)，这叫**摊还 O(1)**。

反过来，元素个数降到容量的一半以下时，`pop` 会把数组缩小，把空间还回去。
比如 64 个元素 `pop` 到只剩 4 个，容量从 64 缩到 8。

### 为什么栈要放在列表末尾

| 操作 | 末尾 | 开头 |
|---|---|---|
| 加元素 | `append(x)`，摊还 O(1) | `insert(0, x)`，O(n) |
| 删元素 | `pop()`，O(1) | `pop(0)`，O(n) |
| 看元素 | `lst[-1]`，O(1) | `lst[0]`，O(1) |

在开头增删时，后面所有指针都要整体挪一位（C 里用 `memmove`），元素越多越慢。
所以栈顶必须放在列表末尾，三个操作才都是 O(1)，书上也是这么写的。

## 二、我们的 Stack 和直接用 list 差在哪

| 方面 | 手写 Stack | 直接用 list |
|---|---|---|
| 时间复杂度 | 一样，都在列表末尾操作 | 一样 |
| 速度 | 每次操作多一层 Python 方法调用，明显慢一些 | 直接调 C 实现的方法 |
| 接口 | 只暴露栈该有的 5 个操作，不会误用成随机访问、在中间插入 | 什么都能做，全靠自觉 |
| 空栈时取元素 | `pop` / `peek` 抛 `IndexError`，来自底层 list | `pop` 抛 `IndexError: pop from empty list`，`lst[-1]` 抛 `IndexError: list index out of range` |
| Python 协议 | 没实现 `__len__`、`__bool__`、`__iter__`、`__repr__`，`len(s)`、`if s:`、`print(s)` 都不好用 | 都支持 |
| 封装 | `self.items` 是公开属性，外面能直接改，绕过栈的约束 | 本来就没有约束 |
| 线程安全 | 没有保证 | 单个 `append` / `pop` 是原子的，但「先看栈顶再弹出」这种组合操作不是 |

一句话：手写 Stack 不会更快，它的价值是把「只能动栈顶」这个约束写进接口，用起来不会出错，代码也更好读。

### 另外几种「栈」

- `collections.deque`：也能当栈（`append` / `pop`），两端都是 O(1)。只在一端操作的话，list 更省内存，也更常用。细节见 [queue.md](queue.md)。
- `queue.LifoQueue`：给多线程用的栈，带锁和阻塞等待。单线程里用不着。
- 函数调用栈：Python 解释器自己用栈记录函数调用，递归太深会抛 `RecursionError`（默认上限 1000 层，可以用 `sys.getrecursionlimit()` 查看）。

## 想自己动手的话

- 给 `Stack` 加上 `__len__`、`__bool__`、`__repr__`，让 `len(s)`、`if s:`、`print(s)` 能用。
- 把 `items` 改成 `_items`，体会 Python 里「约定私有」的写法。
- 用 `sys.getsizeof` 打印连续 `append` 时 list 的大小变化，自己验证上面的扩容规律。
- 用 `timeit` 比较手写 Stack 和直接用 list 做 100 万次 push / pop 的耗时。

## 参考

- 《Python数据结构与算法分析》：[用 Python 实现栈](https://runestone.academy/ns/books/published/pythonds/BasicDS/ImplementingaStackinPython.html)
- 《Hello 算法》：[栈](https://www.hello-algo.com/chapter_stack_and_queue/stack/)
- Python 官方文档：[把列表当作栈使用](https://docs.python.org/3/tutorial/datastructures.html#using-lists-as-stacks)
- Python 官方文档：[queue.LifoQueue](https://docs.python.org/3/library/queue.html#queue.LifoQueue)
- CPython 源码：[Objects/listobject.c](https://github.com/python/cpython/blob/3.13/Objects/listobject.c)（扩容逻辑在 `list_resize`）
- Python 官方 wiki：[TimeComplexity](https://wiki.python.org/moin/TimeComplexity)
