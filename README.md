# python-cs

用 Python 手写数据结构和经典算法，再加上自己的练习题，用来学习。

- 参考书：Miller、Ranum 的《Python数据结构与算法分析》（*Problem Solving with Algorithms and Data Structures using Python*）。
- 方法名、参数、返回值按书上的抽象数据类型（ADT）定义来写。
- 底层只用 list、dict 这类内置基础类型，不拿 `collections.deque`、`heapq` 这类现成结构顶替。

## 目录

按书上的章节分，`src/`、`tests/`、`docs/further-reading/` 三边的目录结构一一对应。

```
src/
  data_structures/   数据结构，一个结构一个文件
    linear/          线性结构（第 3 章）：栈、队列、双端队列、无序列表、有序列表
    hashing/         散列（第 5 章）：散列表
    tree/            树（第 6 章）：二叉树、二叉堆、二叉搜索树、AVL 树
    graph/           图（第 7 章）：图、顶点
    comparable.py    需要比大小的结构共用的类型约束
  algorithms/        经典算法，一个算法一个文件
    recursion/       递归（第 4 章）
    searching/       查找（第 5 章）
    sorting/         排序（第 5 章）
    tree/            树的算法（第 6 章）：遍历、解析树
    graph/           图的算法（第 7 章）：BFS、DFS、最短路径、最小生成树
  problems/          自己加的练习题，一题一个文件
tests/               测试
docs/
  cheatsheet.md      常用操作速查
  further-reading/   拓展阅读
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
| 散列（第 5 章） | 散列表 HashTable | `hashing/hash_table.py` | 接口已定，待实现 |
| 树（第 6 章） | 二叉树 BinaryTree | `tree/binary_tree.py` | 接口已定，待实现 |
| | 二叉堆 BinaryHeap | `tree/binary_heap.py` | 接口已定，待实现 |
| | 二叉搜索树 BinarySearchTree、节点 TreeNode | `tree/binary_search_tree.py` | 接口已定，待实现 |
| | AVL 树 AVLTree | `tree/avl_tree.py` | 接口已定，待实现 |
| 图（第 7 章） | 图 Graph、顶点 Vertex | `graph/graph.py` | 接口已定，待实现 |

文件路径都在 `src/data_structures/` 下。

### 算法

`src/algorithms/` 的各章目录已建好，算法还没开始写。每个子包的 `__init__.py` 里列了书上这一章的算法，可以当待办清单。

## 文档

- [常用操作速查](docs/cheatsheet.md)：本仓库各 ADT 的操作和返回值，以及 list、dict、set、deque、heapq 的常用方法、复杂度和出错行为。
- 拓展阅读：讲标准库或真实世界里的实现，并对比手写版本差在哪。一个数据结构一篇，路径和 `src/` 对应。
  - [栈 Stack](docs/further-reading/data_structures/linear/stack.md)：list 的动态数组实现；泛型 `class Stack[T]`
  - [队列 Queue](docs/further-reading/data_structures/linear/queue.md)：collections.deque 的分块链表实现
  - [无序列表 UnorderedList](docs/further-reading/data_structures/linear/unordered_list.md)：找不到元素时怎么抛异常；`raise ValueError` 带不带信息；f-string 的 `!r`

## 上手

需要 [uv](https://docs.astral.sh/uv/)。Python 版本（3.13）由 `.python-version` 指定。

```bash
uv sync                            # 装依赖
uv run pre-commit install          # 装 git hook，提交时自动跑 ruff、mypy、pytest
uv run pytest -q                   # 跑测试
uv run ruff check --fix .          # lint
uv run ruff format .               # 格式化
uv run mypy                        # 类型检查（strict 模式）
```

## 约定

- **命名**：方法名跟书上一致，比如 `isEmpty`、`size`、`enqueue`，不改成 `is_empty`。
- **返回值**：
  - 只改状态的操作返回 None，取出元素的操作返回那个元素。
  - 书上定义「查不到返回 None」的照书上，比如映射的 `get(key)`。
- **出错抛异常**：
  - 空结构上取元素抛 `IndexError`。
  - 删除不存在的键抛 `KeyError`。
  - `remove` / `index` 找不到元素抛 `ValueError`。
- **类型**：全部写类型注解，容器用泛型（`Stack[int]`），mypy strict 检查。
- **注释**：注释和 docstring 用中文。
- **测试**：实现写完的结构都要有 pytest 测试。

完整的规矩（也是给 AI agent 看的）见 [AGENTS.md](AGENTS.md)。
