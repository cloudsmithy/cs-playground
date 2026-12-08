# 项目里用到的不常见技巧

这个仓库里用到的、平时不太常见的工具用法和小技巧，每条写清是什么、仓库里哪里用了、怎么用。文中的输出都是实际跑出来的。

- [Git](#git)
- [Python 工具链](#python-工具链)
- [Go](#go)
- [动画演示](#动画演示)
- [脚本和 shell](#脚本和-shell)
- [AI agent 的规矩文件](#ai-agent-的规矩文件)

---

## Git

### 1. 提交前自动检查：pre-commit 钩子

**是什么**：Git 在某些时刻会运行 `.git/hooks/` 里对应名字的脚本，叫「钩子」（hook）。`git commit` 生成提交之前，会先运行 `.git/hooks/pre-commit`，脚本返回非 0，这次提交就取消。

本仓库用 [pre-commit](https://pre-commit.com) 这个工具管理钩子：

- `uv run pre-commit install` 往 `.git/hooks/pre-commit` 写一个小脚本，脚本做的事就是「读 `.pre-commit-config.yaml`，按顺序跑里面的检查」。
- `.git/hooks/` 不进版本库，**新 clone 下来要再 install 一次**，否则提交时什么都不跑。
- 只在 `git commit` 时跑，`git push` 不跑（那是另一个钩子 `pre-push`，没装）。

**配置**：`.pre-commit-config.yaml`，用的是 `repo: local` + `language: system`，意思是「直接运行本机的命令」，不让 pre-commit 自己下载、建环境。命令都写成 `uv run ...`，用的就是项目自己的虚拟环境，和手动跑的版本完全一致。

| 钩子 | 命令 | 关键字段 |
|---|---|---|
| ruff check | `uv run ruff check --fix` | `types: [python]`：只把暂存的 `.py` 文件传给它 |
| ruff format | `uv run ruff format` | 同上 |
| pytest | `uv run pytest -q` | `pass_filenames: false`：不传文件名；`always_run: true`：没改 Python 也跑 |
| gofmt | `gofmt -l -w` | `types: [go]` |
| go vet | `bash -c 'cd go && go vet ./...'` | `files: ^go/`：只有 `go/` 下有改动才跑 |
| go test | `bash -c 'cd go && go test ./...'` | 同上 |

Go 的两个钩子要先 `cd go`：Go module 的 `go.mod` 在 `go/` 子目录里，在仓库根目录跑 `go test` 找不到它。

**两个容易懵的行为**：

1. **钩子改了文件，也算失败**。`ruff check --fix`、`ruff format`、`gofmt -w` 会直接改文件，pre-commit 发现文件变了，就判失败、取消提交，让你看一眼改动：

   ```
   ruff format..............................................................Failed
   - hook id: ruff-format
   - files were modified by this hook
   ```

   重新 `git add` 再提交就行。

2. **只检查要提交的内容**。改了但没 `git add` 的部分，会先被 stash 起来，跑完再放回去：

   ```
   [WARNING] Unstaged files detected.
   [INFO] Stashing unstaged files to ~/.cache/pre-commit/patch<一串数字>.
   ```

   所以一个文件只 add 了一部分（`git status` 显示 `MM`）时，检查的是暂存区那个版本。如果钩子的自动修复和 stash 起来的改动冲突，它会撤掉修复、原样放回你的改动，不会丢东西：

   ```
   [WARNING] Stashed changes conflicted with hook auto-fixes... Rolling back fixes...
   [INFO] Restored changes from ~/.cache/pre-commit/patch<一串数字>.
   ```

**手动跑**：

```bash
uv run pre-commit run                 # 只查已暂存的文件，和提交时一样
uv run pre-commit run --all-files     # 查所有文件
uv run pre-commit run pytest          # 只跑一个钩子（写 id）
```

`git commit --no-verify` 能跳过钩子，本仓库规定不用。

### 2. 作者信息只配在这个仓库

```bash
git config --local user.name cloudsmithy
git config --local user.email <邮箱>
```

`--local` 写进 `.git/config`，只对这个仓库生效，不影响全局配置。查当前生效的值从哪来：

```
$ git config --show-scope --get user.name
local	cloudsmithy
```

### 3. 只提交一部分

- `git add 文件1 文件2`：只暂存指定文件，别的改动留在工作区。
- `git restore --staged 文件`：把文件移出暂存区，改动还在。
- `git diff --cached`：看「这次要提交什么」；`git diff`：看「改了但还没暂存什么」。
- `git status --short` 的两列：第一列是暂存区，第二列是工作区。`M ` 是改动全部暂存了，` M` 是全没暂存，`MM` 是暂存了一部分之后又改了。

### 4. 扫一遍有没有个人信息

```bash
# 工作区，包括还没 git add 的新文件
git grep --untracked -n -I -E '@|/Users/|token|password|secret'
# 所有历史提交
git grep -n -I -E '@|/Users/|token|password|secret' $(git rev-list --all)
```

- `--untracked`：连没被 Git 跟踪的文件一起搜，新建的文件也能查到。
- `-I`：跳过二进制文件。
- `$(git rev-list --all)`：列出所有提交，`git grep` 会逐个搜。已经提交过的东西，只改当前文件不够，历史里还在。

### 5. gh：改仓库名、不 clone 读文件

```bash
# 改名，GitHub 会把旧地址自动跳转到新地址
gh repo rename cs-playground --yes
# 本地 remote 也跟着改
git remote set-url origin https://github.com/cloudsmithy/cs-playground.git
# 改仓库描述
gh repo edit --description "..."
```

不 clone 整个仓库、只读其中一个文件（Go Tour 的练习原题、辅助包就是这么拿的）：

```bash
gh api repos/golang/tour/contents/tree/tree.go --jq .content | base64 -d
```

GitHub API 返回的文件内容是 base64，`--jq .content` 取出来再解码。

---

## Python 工具链

### 1. 项目本身不打包：`package = false`

`pyproject.toml` 里：

```toml
[tool.uv]
package = false
```

告诉 uv 这个项目只是一堆代码，不是要安装的包。`uv sync` 只装依赖，不会尝试把项目本身装进虚拟环境，也就不需要 `src/包名/__init__.py` 这种固定结构。

### 2. pytest 直接找到 `src/` 里的代码

```toml
[tool.pytest.ini_options]
pythonpath = ["src"]
addopts = ["--import-mode=importlib"]
```

- `pythonpath = ["src"]`：跑测试时把 `src/` 加进 `sys.path`，测试里直接 `from data_structures.linear.stack import Stack`，不用先安装。
- `--import-mode=importlib`：不同目录下的测试文件可以重名（比如以后 `tests/data_structures/tree/` 和 `tests/algorithms/tree/` 下都放一个 `test_traversal.py`），也不会和 `src/` 里的包名冲突。默认模式下测试文件重名会报错。

### 3. ruff 也会格式化 Markdown 里的 Python 代码块

ruff 0.17 跑 `ruff format .` 时，会顺带格式化 `.md` 文件里 ```` ```python ```` 代码块的内容，别的语言的代码块不动：

````
$ ruff format --diff t.md
--- t.md
+++ t.md
@@ -1,7 +1,7 @@
 # t

 ```python
-x=[1,2]
+x = [1, 2]
 ```
````

所以文档里的 Python 代码也要符合格式。最容易踩的是**行尾对齐的注释**，格式化后对不齐了，所以注释写在代码上一行。

### 4. `pytest.raises(match=...)` 是正则

```python
with pytest.raises(ValueError, match=re.escape("'dog ' is not in list")):
    ulist.remove("dog ")
```

`match` 按正则表达式匹配报错信息，信息里有 `.`、`(`、`[` 这类字符时要先 `re.escape`，不然会被当成正则语法。

---

## Go

### 1. 示例函数：会自动核对输出的文档

Go Tour 教程的示例都写在 `example_test.go` 里：

```go
func Example_imports() {
	fmt.Printf("Now you have %g problems.\n", math.Sqrt(7))
	// Output: Now you have 2.6457513110645907 problems.
}
```

- 函数名以 `Example` 开头，`go test` 会运行它，把打印的内容和 `// Output:` 后面的文字逐字比较，不一样就 FAIL，并打出 `got:` 和 `want:`。
- 所以讲解里贴的输出永远是真的：代码一改、输出变了，测试就挂。
- 输出顺序不固定（比如遍历 map）用 `// Unordered output:`。
- **不写 `// Output:` 的示例只编译、不运行**，适合输出每次都不一样的（随机数、时间、goroutine 调度）。

### 2. 坑：注释紧挨着 `// Output:`，示例会被悄悄跳过

```go
func Example_merged() {
	fmt.Println("hi")
	// 这行注释紧挨着下一行
	// Output: bye
}

func Example_separated() {
	fmt.Println("hi")
	// 这行注释和下一行之间空了一行

	// Output: bye
}
```

两个示例的输出都写错了（打印 hi，期望 bye），但 `go test -v` 只运行了第二个：

```
=== RUN   Example_separated
--- FAIL: Example_separated (0.00s)
got:
hi
want:
bye
FAIL
```

第一个的 `// Output:` 和上一行注释连成了一整段，Go 认不出来，就当它没写 Output，只编译不运行，**也不报错**。注释和 `// Output:` 之间要空一行。

### 3. `internal/` 目录

`go/tour/internal/` 下的包，只能被 `go/tour/` 里的代码导入，别处导入编译报错。这是 Go 编译器的规则，用来放「只给自己用、不对外」的代码。

### 4. 把别人的小包复制进来

Go Tour 的练习要用 `golang.org/x/tour` 里的四个辅助包。本机连不上 Go 的模块代理，就从 GitHub 上把源码原样复制到 `go/tour/internal/`，同目录放上原来的 BSD 许可证，在 README 里写明来源和改了什么。好处是 `go/` 没有任何外部依赖，离线也能 `go test`。

### 5. 只对一条命令换 Go 模块代理

```bash
GOPROXY=https://proxy.golang.org,direct go get golang.org/x/tour@latest
```

环境变量写在命令前面，只对这一条命令生效，不改 `go env -w` 的全局设置。

### 6. 在 Python 仓库里放一个独立的 Go module

`go/go.mod` 让 `go/` 自成一个 module，和外面的 Python 互不干扰：Python 的工具不看 `.go` 文件，Go 的工具只管 `go/` 下面。命令都要在 `go/` 里跑（或者 `cd go && ...`）。

---

## 动画演示

`docs/visualizations/` 里的 HTML 动画。

### 1. three.js 不用打包：importmap

```html
<script type="importmap">
{ "imports": { "three": "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js" } }
</script>
<script type="module">
import * as THREE from "three";
</script>
```

importmap 告诉浏览器 `import "three"` 去哪个地址下载，不用 npm、不用打包工具，一个 HTML 文件双击就能打开（第一次要联网下载 three.js）。

### 2. 用网址参数直接打开某一步

```
unordered_list_remove.html?item=1&step=3
unordered_list_remove.html?c=1&step=6
```

页面启动时读 `location.search`，直接跳到指定的情况和步骤。方便截图检查，也方便把某一步发给别人看。

### 3. 用无头 Chrome 截图，确认 WebGL 能渲染

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless=new --use-angle=swiftshader --enable-unsafe-swiftshader \
  --window-size=1400,850 --virtual-time-budget=6000 \
  --screenshot=/tmp/shot.png "file://$PWD/unordered_list_remove.html?step=5"
```

- `--headless=new`：不开窗口。
- `--use-angle=swiftshader --enable-unsafe-swiftshader`：用 CPU 软件渲染 WebGL，没有显卡的环境也能画出来。
- `--virtual-time-budget=6000`：先让页面跑 6 秒（虚拟时间）再截图，等动画和网络加载完。

---

## 脚本和 shell

### 1. 用语法树精确删掉类型注解

去掉全仓库的类型注解时，没有用正则（会误伤），也没有用 `ast.unparse`（会把注释全丢掉），而是：

1. 用 `ast.parse` 找到每个注解在源码里的**起止位置**；
2. 只把那一段文本删掉，其余原样保留。

坑：`ast` 给的 `col_offset` 是 **UTF-8 字节数**，不是字符数。同一行前面有中文的话，两者对不上：

```
$ python3 -c '...'
col_offset = 14 | 按字符数应是 10 | 按 UTF-8 字节数是 14
```

所以要先把源码 `encode()` 成字节，在字节上删，最后再 `decode()`。

### 2. zsh 里别用 `path` 当变量名

zsh 里小写的 `path` 是一个和 `PATH` 绑在一起的数组，给它赋值就改掉了 PATH，之后的命令全找不到：

```
$ zsh -c 'for path in a b; do :; done; echo "PATH=$PATH"; ls'
PATH=b
zsh:1: command not found: ls
```

循环变量换个名字，比如 `p`、`file`。

### 3. 给命令加超时

怀疑代码会死循环时，给命令加个时间上限：

```bash
# 本机 macOS 自带 /usr/bin/timeout
timeout 5 uv run pytest -q
# 没有 timeout 的系统，用 perl 也行
perl -e 'alarm 5; exec @ARGV' uv run pytest -q
```

perl 这招是先设一个 5 秒的闹钟，再用 `exec` 把自己换成要跑的命令，闹钟还在，到点进程就被 `SIGALRM` 结束，退出码是 142（128 + 信号编号 14）。

---

## AI agent 的规矩文件

- 规矩只写一份，在 `AGENTS.md`，不同的 AI 编程工具都读它。
- Claude Code 只认 `CLAUDE.md`，所以 `CLAUDE.md` 里只写一行导入：

  ```
  @AGENTS.md
  ```

  `@路径` 会把那个文件的内容整个导入进来，两边不用各维护一份。

## 参考

- pre-commit：[官方文档](https://pre-commit.com)；Git 钩子：[Git Hooks](https://git-scm.com/book/en/v2/Customizing-Git-Git-Hooks)
- uv：[项目配置](https://docs.astral.sh/uv/concepts/projects/config/)
- pytest：[导入模式](https://docs.pytest.org/en/stable/explanation/pythonpath.html)
- Go 示例函数：[Testable Examples in Go](https://go.dev/blog/examples)；`internal` 目录：[Go 1.4 release notes](https://go.dev/doc/go1.4#internalpackages)
- importmap：[MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script/type/importmap)
- Claude Code 的 CLAUDE.md 导入：[Memory](https://docs.anthropic.com/en/docs/claude-code/memory)
