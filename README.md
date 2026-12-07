# python-cs

用 Python 手写数据结构和常用算法题，用来学习。

数据结构按 Miller、Ranum 的《Python数据结构与算法分析》（*Problem Solving with Algorithms and Data Structures using Python*）里的抽象数据类型（ADT）定义来实现，底层只用 Python 内置的 list 等基础类型，不用 `collections.deque` 这类现成结构顶替。

## 目录

```
src/
  data_structures/   数据结构，一个结构一个文件（栈、队列、链表……）
  problems/          常用算法题，一题一个文件
tests/               测试，目录结构和 src/ 对应
docs/
  further-reading/   拓展阅读：标准库的实际实现，以及和手写版本的对比
```

## 进度

| 数据结构 | 文件 | 状态 |
|---|---|---|
| 栈 Stack | `src/data_structures/stack.py` | 已实现，有测试 |
| 队列 Queue | `src/data_structures/queue.py` | 已实现，待写测试 |
| 链表 | `src/data_structures/link_list.py` | 草稿 |

## 拓展阅读

一个数据结构一篇，文件名和 `src/data_structures/` 里的模块同名。

- [栈 Stack](docs/further-reading/stack.md)：list 的动态数组实现，手写 Stack 和直接用 list 的差别
- [队列 Queue](docs/further-reading/queue.md)：collections.deque 的分块链表实现，手写 Queue 和 deque 的差别

## 上手

需要 [uv](https://docs.astral.sh/uv/)，Python 版本（3.13）由 `.python-version` 指定。

```bash
uv sync                            # 装依赖
uv run pre-commit install          # 装 git hook，提交时自动跑 ruff 和 pytest
uv run pytest -q                   # 跑测试
uv run ruff check --fix .          # lint
uv run ruff format .               # 格式化
```

## 约定

- 方法名跟书上一致，比如 `isEmpty`、`size`、`enqueue`。
- 只改状态的操作返回 None，取出元素的操作返回那个元素；空结构上取元素抛 `IndexError`。
- 注释和 docstring 用中文。
- 每个结构都有对应的 pytest 测试。

更详细的规矩（也是给 AI agent 看的）见 [AGENTS.md](AGENTS.md)。
