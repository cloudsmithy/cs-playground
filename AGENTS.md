# AGENTS.md

给在这个仓库里干活的 AI agent 看的规矩。Claude Code 通过 `CLAUDE.md` 导入本文件，其他 agent 直接读这里。

## 项目

用 Python 手写数据结构和常用算法题，用来学习。

- `src/data_structures/`：栈、队列、链表等，一个结构一个文件
- `src/problems/`：算法题，每题一个文件，题解函数和题目同名
- `tests/`：目录结构和 `src/` 对应，`tests/data_structures/test_stack.py` 测 `src/data_structures/stack.py`
- Python 3.13，依赖和虚拟环境用 uv 管
- `docs/further-reading/`：拓展阅读，一个数据结构一篇 Markdown，文件名和 `src/data_structures/` 里的模块同名（`stack.py` 对应 `stack.md`），讲标准库或真实世界里的实现，并对比本仓库手写的版本差在哪

## 常用命令

```bash
uv sync                            # 装依赖
uv run pytest -q                   # 跑测试
uv run ruff check --fix .          # lint，flake8 的规则也在这里面
uv run ruff format .               # 格式化
uv run mypy                        # 类型检查
uv run pre-commit run --all-files  # 提交前全量跑一遍
```

改完代码至少跑测试、`ruff check` 和 `mypy`，都过了才算完。

## 算法和接口：按公开的定义来

- 参考书是 Miller、Ranum 的《Python数据结构与算法分析》（原书 *Problem Solving with Algorithms and Data Structures using Python*）。数据结构的方法名、参数、返回值按书上的抽象数据类型（ADT）定义写，不自创变体。
- 书上没有的，按公开资料里的通行做法（教科书、维基百科、Python 官方文档）。只用公开资料，不用任何不公开的代码或资料。
- 数据结构自己实现。底层可以用 Python list，但不要拿 `collections.deque`、`queue`、`heapq` 这类现成结构顶替。
- 类的 docstring 写清实现方式和各操作的时间复杂度。

书上第 3 章几个 ADT 的签名和返回值，写新结构时照这个格式对齐（`T` 是元素类型）：

| 结构 | 签名 | 返回 |
|---|---|---|
| 栈 `Stack[T]` | `push(item: T) -> None` | 无 |
| | `pop() -> T` | 被移除的栈顶元素 |
| | `peek() -> T` | 栈顶元素，不移除 |
| 队列 `Queue[T]` | `enqueue(item: T) -> None` | 无 |
| | `dequeue() -> T` | 被移除的队头元素 |
| 通用 | `isEmpty() -> bool` | 是否为空 |
| | `size() -> int` | 元素个数 |

返回值的通用约定：

- 只改状态的操作返回 None，跟 `list.append` 一样；取出元素的操作返回那个元素，跟 `list.pop` 一样。
- 不把内部的 list 直接返回出去。
- 出错抛异常，空结构上 `pop` / `dequeue` / `peek` 抛 `IndexError`，不返回 None、-1 这类错误码。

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
- 类型检查用 mypy 的 strict 模式，配置在 `pyproject.toml`，pre-commit 里也会跑。方法体只有 docstring 的骨架不会报"缺少 return"，写了实现就照常检查。不要用 `# type: ignore` 糊过去，改代码。
- 签名已经写了 `-> None`，就不用再写测试去测"返回 None"，mypy 会管。

## 测试

- 用 pytest。每个测试用 fixture 拿一个新实例，每个测试函数写一句中文 docstring，按 `# ---------- push ----------` 这种注释分组。
- 覆盖空结构、单元素、多元素的顺序，以及 None、0、`""` 这类假值元素。
- 改了行为，代码、docstring、测试三处一起改。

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
- 骨架阶段类的 docstring 只写这个 ADT 是什么；实现方式和时间复杂度等用户写完实现再补。
- 测试也由用户写，不要替新结构生成测试文件。
- `src/problems/` 里的习题用户自己加，agent 不出题、不写题解。
- 用户明确说「帮我实现」「写测试」时才写实现和测试。
- 拓展阅读放 `docs/further-reading/`：先讲实际实现，再用表格对比手写版本，最后给官方文档、源码等公开参考链接。

## 做事范围

只做被要求的事。发现别的问题说出来，不要顺手改。

## 汇报格式

- 用中文，先说结论。
- 说清改了哪些文件、为什么改，测试和 lint 的结果；失败就贴失败输出。
- 没做的、跳过的、发现了但没改的，单独说。
