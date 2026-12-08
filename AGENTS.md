# AGENTS.md

给在这个仓库里干活的 AI agent 看的规矩。Claude Code 通过 `CLAUDE.md` 导入本文件，其他 agent 直接读这里。

## 项目

仓库叫 `cs-playground`，用来学习，分两部分：

1. **Python**：手写数据结构和经典算法，再加上用户自己的练习题。`data_structures` 和 `algorithms` 按书上章节分子包；`src/`、`tests/`、`docs/further-reading/` 的目录结构一一对应。
2. **Go**：`go/` 目录，Go Tour 的中文手把手教程，规矩见下面「Go（`go/` 目录）」一节。

除了「Go」那一节，本文件的规矩都是给 Python 部分定的。

Python 部分的目录：

- `src/data_structures/`：数据结构，按书上章节分子包，一个结构一个文件：
  - `linear/`：线性结构（第 3 章）：栈、队列、双端队列、无序列表、有序列表；动态数组（《Hello 算法》第 4 章）
  - `hashing/`：散列（第 5 章）：散列表
  - `tree/`：树（第 6 章）：二叉树、二叉堆、二叉搜索树、AVL 树；二叉树的数组表示（《Hello 算法》第 7 章）
  - `graph/`：图（第 7 章）：图和顶点
  - `comparable.py`：需要比大小的结构共用的泛型上界
  - 新结构放进对应章节的子包，并在子包的 `__init__.py` 里登记；书上新章节就新建子包
- `src/algorithms/`：书上的经典算法，按章节分子包，一个算法一个文件：`recursion/`（第 4 章）、`searching/`、`sorting/`（第 5 章）、`tree/`（第 6 章）、`graph/`（第 7 章）；只有《Hello 算法》有的：`divide_and_conquer/`（第 12 章）、`backtracking/`（第 13 章）、`dynamic_programming/`（第 14 章）、`greedy/`（第 15 章）。算法用到的结构从 `data_structures` 导入，不在这里重新实现
- `src/problems/`：用户自己加的练习题，每题一个文件，题解函数和题目同名。书上讲的标准算法放 `algorithms/`，不放这里
- `tests/`：和 `src/` 一一对应，`tests/data_structures/linear/test_stack.py` 测 `src/data_structures/linear/stack.py`
- `docs/`：
  - `cheatsheet.md`：常用操作速查，新结构的操作表也加到这里
  - `review.md`：复习总表。用户第一次没写好的操作登记到这里：错在哪、要记住什么、状态勾选框；几个操作里重复犯的错单独列一张表；变形练习只列标题和勾选框，题目和提示在 `practice/` 里。用户说复习完了才打勾
  - `practice/`：多加练习，路径和 `src/` 对应，一个结构一篇，按操作分节。用户第一次没写好的操作就记进来：写错的地方、变形题和提示；**不写答案**。语气直说「第一次写得不好，要复习」，不用委婉
  - `further-reading/`：拓展阅读，路径和 `src/` 对应，`src/data_structures/linear/stack.py` 对应 `docs/further-reading/data_structures/linear/stack.md`
  - `visualizations/`：动画演示，路径和 `src/` 对应，一个操作一个自包含的 HTML 文件（three.js 从 CDN 加载，不起服务、不监听端口），比如 `docs/visualizations/data_structures/linear/unordered_list_remove.html`。支持用网址参数直接打开某一步，改完用无头 Chrome 截图确认能渲染
- Python 3.13，依赖和虚拟环境用 uv 管
- `go/`：Go 部分，独立的 Go module（`go/go.mod`），Go 1.25

## 常用命令

```bash
uv sync                            # 装依赖
uv run pytest -q                   # 跑测试
uv run ruff check --fix .          # lint，flake8 的规则也在这里面
uv run ruff format .               # 格式化
uv run mypy                        # 类型检查
uv run pre-commit run --all-files  # 提交前全量跑一遍

# Go 部分，在 go/ 目录里跑
cd go
gofmt -l .                         # 列出没格式化的文件，-w 直接改
go vet ./...                       # 静态检查
go test ./...                      # 跑测试和示例
```

改完 Python 代码至少跑测试、`ruff check` 和 `mypy`；改完 Go 代码至少跑 `gofmt`、`go vet`、`go test`。都过了才算完。pre-commit 两边都会跑（Go 的钩子只在 `go/` 下有改动时跑）。

## 算法和接口：按公开的定义来

- 参考书有两本，分工不同：
  - **接口以这本为准**：Miller、Ranum 的《Python数据结构与算法分析》（原书 *Problem Solving with Algorithms and Data Structures using Python*）。数据结构的方法名、参数、返回值按书上的抽象数据类型（ADT）定义写，不自创变体。目录也按它的章节分。
  - **讲解和图解参考这本**：krahets 的《Hello 算法》（开源，[https://www.hello-algo.com](https://www.hello-algo.com)）。原理、动画图解、复杂度分析写得清楚，拓展阅读、练习、复习里讲原理时可以引用它对应章节的链接。
  - **两本是合并关系，不是取交集**：
    - 范围：只要有一本书讲了的结构或算法，本仓库都可以收。书上第一本没有的（比如《Hello 算法》里的数组、回溯、动态规划、贪心），按《Hello 算法》的章节放进对应的目录。
    - 参考链接：两本都讲了的，两本都列；只有一本讲了的，列那一本，另一本写明没有单独讲、看哪一节相关的。不要因为某一本没有就整条不写。
    - 第一本的在线版：[https://runestone.academy/ns/books/published/pythonds/](https://runestone.academy/ns/books/published/pythonds/index.html)，章节页面名和书的源码仓库 `RunestoneInteractive/pythonds` 里 `_sources/` 下的文件名一致。
  - 只有《Hello 算法》有的结构，功能按它来，命名改成本仓库的风格（`isEmpty`、`levelOrder` 这种），参数顺序和 Python 内置类型一致（`insert(index, item)`），模块 docstring 里写一张和书上名字的对应。
  - 两本不一致时，接口和命名按第一本。《Hello 算法》的代码用 snake_case、`ListNode` 这类命名，不要照搬进本仓库的代码。
- 书上没有的，按公开资料里的通行做法（教科书、维基百科、Python 官方文档）。只用公开资料，不用任何不公开的代码或资料。
- 数据结构自己实现。底层可以用 Python list，但不要拿 `collections.deque`、`queue`、`heapq` 这类现成结构顶替。
- 模块 docstring 介绍这个结构：是什么、打个比方、ADT 操作列表、常见用途。
- 类的 docstring 写清实现方式和各操作的时间复杂度。骨架阶段还没有实现，只写这个 ADT 是什么，等实现写完再补实现方式和复杂度。

各 ADT 的签名和返回值（`T` 是元素类型，`K`、`V` 是键和值的类型）。写新结构时照这个格式对齐，完整的操作表见 `docs/cheatsheet.md`：

| 结构 | 签名 | 返回 |
|---|---|---|
| 栈 `Stack[T]` | `push(item: T) -> None` | 无 |
| | `pop() -> T` | 被移除的栈顶元素 |
| | `peek() -> T` | 栈顶元素，不移除 |
| 队列 `Queue[T]` | `enqueue(item: T) -> None` | 无 |
| | `dequeue() -> T` | 被移除的队头元素 |
| 映射（`HashTable[K, V]`、`BinarySearchTree[K, V]`） | `put(key: K, val: V) -> None` | 无 |
| | `get(key: K) -> V \| None` | 值；**键不存在返回 None**（书上的定义） |
| 二叉树 `BinaryTree[T]` | `getLeftChild() -> BinaryTree[T] \| None` | 子树；**没有返回 None**（书上的定义） |
| 图 `Graph[K]` | `addVertex(key: K) -> Vertex[K]` | **新建的顶点**（书上的定义） |
| | `getVertex(vertKey: K) -> Vertex[K] \| None` | 顶点；**没有返回 None**（书上的定义） |
| 通用 | `isEmpty() -> bool` | 是否为空 |
| | `size() -> int` | 元素个数 |

返回值约定，按优先级从高到低：

1. **书上 ADT 明确写了的，照书上来**，哪怕和下面的约定不一样。上表加粗的几处就是这种情况：「查不到」返回 None 是书上定义的正常结果，不算出错。
2. **书上没写的，按 Python 内置类型的习惯**：
   - 只改状态的操作返回 None，跟 `list.append` 一样；取出元素的操作返回那个元素，跟 `list.pop` 一样。
   - 不把内部的 list、dict 直接返回出去，要返回就返回副本或新列表。
3. **出错抛异常，不用返回值表示失败**。「出错」指操作做不下去：
   - 空结构上取元素（`pop`、`dequeue`、`peek`、`delMin`、`findMin`、`removeFront` 等）抛 `IndexError`，跟 `list.pop` 一样。
   - 删除不存在的键（`del t[key]`）抛 `KeyError`，跟 `dict` 一样。
   - 删除或查找下标时元素不存在（`remove(item)`、`index(item)`，书上假设元素一定存在）抛 `ValueError`，跟 `list.remove`、`list.index` 一样。
   - 不要为这些情况返回 None、-1、False 这类错误码。

None 只在第 1 条「书上定义的查不到」时出现。拿不准某个情况算「查不到」还是「出错」，先问用户。

## 代码风格

- 遵守 PEP 8。lint 用 ruff，`pyproject.toml` 里开了 flake8 本体的规则（E/W 是 pycodestyle，F 是 pyflakes，C90 是 mccabe，圈复杂度上限 10），外加 bugbear（B）、isort（I）、pyupgrade（UP）。没有单独装 flake8，ruff 跑的就是同一套规则。
- 格式以 `ruff format` 为准，行宽 88。不要为了让检查通过去改 ruff 配置或加 `# noqa`，去改代码。
- 命名：ADT 方法名跟书一致（`isEmpty`、`size`、`enqueue` 等），不要改成 `is_empty`；其他函数和变量用 snake_case，类用 CapWords。
- 注释和 docstring 用中文。docstring 用 reST 字段：`:param x:`、`:return:`、`:raises X:`。

## 类型注解

- 函数和方法的参数、返回值都要写类型注解。没有返回值的写 `-> None`，`__init__` 和测试函数也一样。骨架也要先把签名的类型写好，类型是接口约定的一部分。
- 变量能从赋值看出类型的不用写；看不出来的要写：空容器、先赋 None 以后再赋值的、`__init__` 里的实例属性，比如 `self.items: list[T] = []`、`popped: list[int] = []`。
- 用 Python 3.13 的写法：`list[int]`、`dict[str, int]`、`X | None`，不用 `typing.List`、`Optional`。
- 容器类用泛型，元素类型写成 `T`：`class Stack[T]:`、`def pop(self) -> T:`。什么都能放的地方用 `object`，不用 `Any`。
- 唯一例外是 `comparable.py` 的 `__lt__(self, other: Any)`：int 的 `__lt__` 只接受 int，写成 `object` 的话 int 就不符合约束了。
- 要比大小的结构（有序列表、二叉堆、二叉搜索树等）用 `Comparable` 当上界：`class OrderedList[T: Comparable]:`。
- 类型检查用 mypy 的 strict 模式，配置在 `pyproject.toml`，pre-commit 里也会跑。方法体只有 docstring 的骨架不会报"缺少 return"，写了实现就照常检查。不要用 `# type: ignore` 糊过去，改代码。
- 签名已经写了 `-> None`，就不用再写测试去测"返回 None"，mypy 会管。

## 测试

- 用 pytest。每个测试用 fixture 拿一个新实例，每个测试函数写一句中文 docstring，按 `# ---------- push ----------` 这种注释分组。
- 覆盖空结构、单元素、多元素的顺序，以及 None、0、`""` 这类假值元素。
- 改了行为，代码、docstring、测试三处一起改。

## Go（`go/` 目录）

Go Tour（[go.dev/tour](https://go.dev/tour)，中文版《Go 语言之旅》[tour.go-zh.org](https://tour.go-zh.org)）的中文手把手教程。

- 章节和 Tour 一致，一章一个目录：`go/tour/basics/`、`flowcontrol/`、`moretypes/`、`methods/`、`generics/`、`concurrency/`。总目录和练习进度在 `go/tour/README.md`。
- 每章目录里：
  - `README.md`：讲解。Tour 的每一页一节，标题后面放 Tour 那一页的链接；每节讲概念、贴代码和输出，写「和 Python 比」；结尾一张「这一章要记住的」表。第 1 章 `basics/README.md` 是样板，新章节照它写。
  - `example_test.go`：讲解里的示例代码，写成 `Example_xxx` 函数，末尾 `// Output:` 是真实输出，`go test` 会逐字核对。输出不固定的（随机数、时间、goroutine 的执行顺序）不写 `// Output:`，讲解里说明为什么。
  - `doc.go`：包注释。
  - 练习：Tour 的一道练习一个文件，只写类型、函数和方法的签名、中文注释，函数体写 `panic("TODO: 自己实现")`（Go 有返回值的函数不能空着，这是骨架阶段唯一的写法）。测试文件 `xxx_test.go` 只留 `package` 一行和一行注释占位。讲解里写题目和提示，**不写答案**。
- `go/tour/internal/`：Tour 练习要用的辅助包（`pic`、`wc`、`reader`、`tree`），从 [golang/tour](https://github.com/golang/tour) 原样复制，BSD 许可，不要改。
- 只用标准库和 `internal/`，不加外部依赖：本机的 Go 模块代理经常连不上，加了依赖 `go test` 就跑不起来。
- 风格：格式以 `gofmt` 为准；命名按 Go 的习惯（导出的名字首字母大写、驼峰），不套用 Python 部分的命名规矩；注释用中文，导出的名字要有以这个名字开头的注释（Go doc 的习惯）。
- 讲解里的运行结果、编译报错要实际跑出来，不要凭印象写。
- 分工和 Python 一样：练习的实现和测试由用户写，用户明确说「帮我实现」「写测试」才写。

## 隐私：不能有 PII

- 代码、注释、测试数据、文档、提交说明里不写任何真实个人信息：人名、邮箱、手机号、证件号、住址、IP、账号 ID；也不写 token、密码、密钥。
- 不写非公开的信息：私有系统名、内网链接、非公开的代码。
- 测试和示例数据用明显是假的值，比如 `alice`、`user@example.com`。
- 唯一例外是作者署名：git 作者信息和 `pyproject.toml` 的 authors 可以有作者名 `cloudsmithy` 和邮箱，其他地方（包括本文件、README、文档）只写 `cloudsmithy`，不写邮箱。
- 提交前用 `git diff --cached` 过一遍，确认没有上面这些东西。

### 发现 PII 就去掉

- 不管是谁写的、什么时候写的，在仓库文件里看到 PII 就去掉：能删就删，要留结构的换成假值（`alice`、`user@example.com`、`192.0.2.1`、`~/` 代替 `/Users/<用户名>/`）。改完告诉用户改了哪个文件哪一行。
- 用户粘贴进来的日志、报错、命令输出，写进仓库前先脱敏：本机路径里的用户名、主机名、IP、账号 ID、token 都要去掉。
- 已经提交的 PII，只改当前文件不够，git 历史里还在；推送过的还已经公开了。这种情况先告诉用户哪些提交里有，改写历史（`git rebase`、`git filter-repo`）和强制推送必须等用户明确同意再做。
- 检查用的命令：`git grep -n -I -E '@|/Users/|token|password|secret'`，查历史加上 `$(git rev-list --all)`。

## Git

- 作者 `cloudsmithy` 已经用 `git config --local` 配在仓库里（邮箱也在里面），直接提交就行。不要动全局 git 配置。
- 提交说明不加 `Co-Authored-By` 之类的 AI 署名。
- 用户让提交才提交，让推才推。
- 不要用 `--no-verify` 跳过 pre-commit。hook 改了文件，重新 `git add` 再提交。
- `.claude/`、`.idea/`、`.venv/` 和各种缓存不入库，`.gitignore` 已经配好。

## 多个 agent 同时干活

这个目录经常同时开着好几个 agent 会话。

- 动手前先 `git status`，改文件前重新读一遍最新内容。
- 别人没提交的改动不要覆盖、不要回滚。
- 提交前看清暂存区里有什么，别把别的会话改到一半的东西一起提交。
- 发现文件在你改的过程中被别人改了，先停下，把情况告诉用户。

## 分工：实现和习题用户自己写

这个仓库是用户自己练手用的，代码主要由用户写，agent 只搭架子。

- 新数据结构：只写类、方法签名和 docstring（按上面 ADT 表格写清参数、返回值、异常），方法体只留 docstring，不加 `pass`（只有 docstring 的函数本身就合法）。实现由用户写。
- 测试也由用户写。新结构可以建一个只有一行 docstring 的空测试文件占位（`"""Deque 的单元测试。"""`），但不要写测试用例。
- 拓展阅读同理：可以建只有标题的空 md 占位，内容等用户要求再写。
- `src/problems/` 里的习题用户自己加，agent 不出题、不写题解。
- 用户明确说「帮我实现」「写测试」时才写实现和测试。

## 拓展阅读怎么写

- 一个数据结构（或算法）一篇，路径和 `src/` 对应。
- 先讲标准库或真实世界里的实际实现，再用表格对比本仓库手写版本差在哪，最后给官方文档、源码等公开参考链接。
- 涉及的 Python 知识点（比如泛型）可以单独成一节。
- 文中的运行结果、报错信息要实际跑出来，不要凭印象写。
- Markdown 里的 Python 代码块也会被 `ruff format` 格式化：注释写在代码上一行，不要写在行尾对齐。

## 做事范围

只做被要求的事。发现别的问题说出来，不要顺手改。

## 汇报格式

- 用中文，先说结论。
- 说清改了哪些文件、为什么改，测试和 lint 的结果；失败就贴失败输出。
- 没做的、跳过的、发现了但没改的，单独说。
