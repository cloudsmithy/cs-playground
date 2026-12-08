# cs-playground

[![CI](https://github.com/cloudsmithy/cs-playground/actions/workflows/ci.yml/badge.svg)](https://github.com/cloudsmithy/cs-playground/actions/workflows/ci.yml)
![Python 3.13](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![Go 1.25](https://img.shields.io/badge/Go-1.25-00ADD8?logo=go&logoColor=white)
[![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

**[进度](#进度) · [Go Tour 教程](#go-tour-中文教程) · [文档](#文档) · [上手](#上手) · [约定](#约定)**

学习笔记，分两部分：

1. **Python：数据结构与算法**。用 Python 手写数据结构和经典算法，再加上自己的练习题，按《Python数据结构与算法分析》和《Hello 算法》的章节组织。下面「目录」到「约定」都是这一部分。
2. **Go：Go Tour 中文手把手教程**。在 [go/](go/README.md) 目录，跟着官方 [A Tour of Go](https://go.dev/tour) 一页一页学，带示例和练习骨架，见[下面](#go-tour-中文教程)。

[![链表 remove 动画：pre / current 和 current / current.next 两种写法对照](docs/images/unordered_list_remove.gif)](docs/visualizations/data_structures/linear/unordered_list_remove.html)

上图是链表 `remove` 的动画演示（three.js）：上下两行同步播放两种写法，橙色是「前一个节点」，蓝色是「正在检查的节点」，红线是要改的那根 `next`。点图片打开源文件，下载后用浏览器打开就能自己操作。

Python 部分：

- 参考书：
  - Miller、Ranum 的《Python数据结构与算法分析》（*Problem Solving with Algorithms and Data Structures using Python*）：方法名、参数、返回值按书上的抽象数据类型（ADT）定义来写，目录也按它的章节分。
  - krahets 的《[Hello 算法](https://www.hello-algo.com)》（开源）：看原理、图解和复杂度分析。两本不一致时，接口按第一本。
- 底层只用 list、dict 这类内置基础类型，不拿 `collections.deque`、`heapq` 这类现成结构顶替。

## 目录

按书上的章节分（两本书合并：只有《Hello 算法》讲的，按它的章节放），`src/`、`tests/`、`docs/further-reading/` 三边的目录结构一一对应。

```
src/
  data_structures/   数据结构，一个结构一个文件
    linear/          线性结构（第 3 章）：栈、队列、双端队列、无序列表、有序列表、动态数组
    hashing/         散列（第 5 章）：散列表
    tree/            树（第 6 章）：二叉树、二叉堆、二叉搜索树、AVL 树、二叉树的数组表示
    graph/           图（第 7 章）：图、顶点
  algorithms/        经典算法，一个算法一个文件
    recursion/       递归（第 4 章）
    searching/       查找（第 5 章）
    sorting/         排序（第 5 章）
    tree/            树的算法（第 6 章）：遍历、解析树
    graph/           图的算法（第 7 章）：BFS、DFS、最短路径、最小生成树
    divide_and_conquer/  分治（《Hello 算法》第 12 章）
    backtracking/    回溯（《Hello 算法》第 13 章）
    dynamic_programming/ 动态规划（《Hello 算法》第 14 章）
    greedy/          贪心（《Hello 算法》第 15 章）
  problems/          自己加的练习题，一题一个文件
tests/               测试
docs/
  notes.md           学习记录：哪天写了哪些数据结构和算法
  cheatsheet.md      常用操作速查
  tricks.md          项目里用到的不常见技巧
  review.md          复习：第一次写得不好的操作、反复犯的错、变形练习进度
  further-reading/   拓展阅读
  practice/          多加练习：第一次没写好、要复习的
  visualizations/    动画演示（three.js），路径和 src/ 对应
go/                  Go 部分：Go Tour 中文教程
```

## 进度

### 数据结构

| 分类 | 数据结构 | 文件 | 状态 |
|---|---|---|---|
| 线性（第 3 章） | 栈 Stack | `linear/stack.py` | 已实现，有测试 |
| | 队列 Queue | `linear/queue.py` | 已实现，待写测试 |
| | 双端队列 Deque | `linear/deque.py` | 接口已定，待实现 |
| | 无序列表 UnorderedList | `linear/unordered_list.py` | 接口已定，待实现 |
| | 有序列表 OrderedList | `linear/ordered_list.py` | 接口已定，待实现 |
| | 动态数组 ArrayList（《Hello 算法》） | `linear/array_list.py` | 接口已定，待实现 |
| 散列（第 5 章） | 散列表 HashTable | `hashing/hash_table.py` | 接口已定，待实现 |
| 树（第 6 章） | 二叉树 BinaryTree | `tree/binary_tree.py` | 接口已定，待实现 |
| | 二叉堆 BinaryHeap | `tree/binary_heap.py` | 接口已定，待实现 |
| | 二叉搜索树 BinarySearchTree、节点 TreeNode | `tree/binary_search_tree.py` | 接口已定，待实现 |
| | AVL 树 AVLTree | `tree/avl_tree.py` | 接口已定，待实现 |
| | 二叉树的数组表示 ArrayBinaryTree（《Hello 算法》） | `tree/array_binary_tree.py` | 接口已定，待实现 |
| 图（第 7 章） | 图 Graph、顶点 Vertex | `graph/graph.py` | 接口已定，待实现 |

文件路径都在 `src/data_structures/` 下。

### 算法

| 分类 | 算法 | 文件 | 状态 |
|---|---|---|---|
| 递归（第 4 章） | 列表求和 listsum | `recursion/list_sum.py` | 接口已定，待实现 |
| | 整数转任意进制字符串 toStr、toStrStack | `recursion/to_str.py` | 已实现，待写测试 |
| | 螺旋线 drawSpiral（turtle） | `recursion/spiral.py` | 接口已定，待实现 |
| | 分形树 tree（turtle） | `recursion/fractal_tree.py` | 接口已定，待实现 |
| | 谢尔平斯基三角形 sierpinski（turtle） | `recursion/sierpinski.py` | 接口已定，待实现 |
| | 汉诺塔 moveTower | `recursion/hanoi.py` | 接口已定，待实现 |
| | 探索迷宫 searchFrom、Maze（turtle） | `recursion/maze.py` | 接口已定，待实现 |
| | 找零问题 recMC、recDC、dpMakeChange | `recursion/make_change.py` | 接口已定，待实现 |
| 查找（第 5 章） | 顺序查找 sequentialSearch、orderedSequentialSearch | `searching/sequential_search.py` | 接口已定，待实现 |
|  | 二分查找 binarySearch、binarySearchRecursive | `searching/binary_search.py` | 接口已定，待实现 |
| 排序（第 5 章） | 冒泡排序 bubbleSort、shortBubbleSort | `sorting/bubble_sort.py` | 接口已定，待实现 |
|  | 选择排序 selectionSort | `sorting/selection_sort.py` | 接口已定，待实现 |
|  | 插入排序 insertionSort | `sorting/insertion_sort.py` | 接口已定，待实现 |
|  | 希尔排序 shellSort | `sorting/shell_sort.py` | 接口已定，待实现 |
|  | 归并排序 mergeSort | `sorting/merge_sort.py` | 接口已定，待实现 |
|  | 快速排序 quickSort | `sorting/quick_sort.py` | 接口已定，待实现 |
|  | 堆排序 heapSort（《Hello 算法》） | `sorting/heap_sort.py` | 接口已定，待实现 |
|  | 桶排序 bucketSort（《Hello 算法》） | `sorting/bucket_sort.py` | 接口已定，待实现 |
|  | 计数排序 countingSort（《Hello 算法》） | `sorting/counting_sort.py` | 接口已定，待实现 |
|  | 基数排序 radixSort（《Hello 算法》） | `sorting/radix_sort.py` | 接口已定，待实现 |

文件路径都在 `src/algorithms/` 下。树、图、分治、回溯、动态规划、贪心的目录已建好，还没开始写，每个子包的 `__init__.py` 里列了书上这一章的算法，可以当待办清单。

## 文档

- [学习记录](docs/notes.md)：哪天写了哪些数据结构和算法。
- [不常见的技巧](docs/tricks.md)：项目里用到的 pre-commit 钩子、pytest 配置、Go 示例函数、无头 Chrome 截图等，以及踩过的坑。
- [常用操作速查](docs/cheatsheet.md)：本仓库各 ADT 的操作和返回值，以及 list、dict、set、deque、heapq 的常用方法、复杂度和出错行为。
- 拓展阅读：讲标准库或真实世界里的实现，并对比手写版本差在哪。一个数据结构一篇，路径和 `src/` 对应。
  - [栈 Stack](docs/further-reading/data_structures/linear/stack.md)：list 的动态数组实现
  - [队列 Queue](docs/further-reading/data_structures/linear/queue.md)：collections.deque 的分块链表实现
  - [无序列表 UnorderedList](docs/further-reading/data_structures/linear/unordered_list.md)：找不到元素时怎么抛异常；`raise ValueError` 带不带信息；f-string 的 `!r`

- [复习](docs/review.md)：第一次写得不好的操作，每条写清错在哪、要记住什么，带复习和练习的进度勾选框。
- 多加练习：第一次没写好、要复习的操作，附变形题。只有题目和提示，不给答案。
  - [无序列表（链表）](docs/practice/data_structures/linear/unordered_list.md)：remove、insert

## Go Tour 中文教程

在 [go/tour/](go/tour/README.md)，章节和官方 Tour 一致。每章一个目录：`README.md` 是讲解（每页一节，带「和 Python 比」），`example_test.go` 是能跑的示例，练习文件只有签名，自己实现、自己写测试。

| 章 | 内容 | 练习 |
|---|---|---|
| 1 [基础](go/tour/basics/README.md) | 包、变量和函数 | 无 |
| 2 [流程控制](go/tour/flowcontrol/README.md) | for、if、switch、defer | 1 道 |
| 3 [更多类型](go/tour/moretypes/README.md) | 指针、结构体、切片、映射、闭包 | 3 道 |
| 4 [方法和接口](go/tour/methods/README.md) | 接收者、接口、错误、Reader、图像 | 5 道 |
| 5 [泛型](go/tour/generics/README.md) | 类型参数、泛型类型 | 1 道 |
| 6 [并发](go/tour/concurrency/README.md) | goroutine、channel、select、互斥锁 | 2 道 |

练习进度见 [go/tour/README.md](go/tour/README.md#练习进度)。

## 上手

需要 [uv](https://docs.astral.sh/uv/)。Python 版本（3.13）由 `.python-version` 指定。

```bash
uv sync                            # 装依赖
uv run pre-commit install          # 装 git hook，提交时自动跑 ruff、pytest（改了 go/ 还会跑 gofmt、go vet、go test）
uv run pytest -q                   # 跑测试
uv run ruff check --fix .          # lint
uv run ruff format .               # 格式化
```

Go 部分需要 Go 1.25，在 `go/` 目录里跑：

```bash
go test ./...                      # 跑全部测试和示例
go vet ./...                       # 静态检查
gofmt -l .                         # 列出没格式化的文件
```

## 约定

Python 部分的约定（Go 部分见 [go/README.md](go/README.md#约定)）：

- **命名**：方法名跟书上一致，比如 `isEmpty`、`size`、`enqueue`，不改成 `is_empty`。
- **返回值**：
  - 只改状态的操作返回 None，取出元素的操作返回那个元素。
  - 书上定义「查不到返回 None」的照书上，比如映射的 `get(key)`。
- **出错抛异常**：
  - 空结构上取元素抛 `IndexError`。
  - 删除不存在的键抛 `KeyError`。
  - `remove` / `index` 找不到元素抛 `ValueError`。
- **类型**：不写类型注解、不用泛型，参数和返回值写在 docstring 里。
- **注释**：注释和 docstring 用中文。
- **测试**：实现写完的结构都要有 pytest 测试。

完整的规矩（也是给 AI agent 看的）见 [AGENTS.md](AGENTS.md)。
