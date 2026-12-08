# internal：Go Tour 自带的辅助包

Go Tour 的几道练习要用 `golang.org/x/tour` 里的辅助包，这里原样复制了一份，不用联网下载依赖。

| 包 | 原来的导入路径 | 用在哪道练习 | 作用 |
|---|---|---|---|
| `pic` | `golang.org/x/tour/pic` | 切片（Pic）、图像（Image） | `pic.Show` / `pic.ShowImage` 把图片编成 base64 打印出来 |
| `wc` | `golang.org/x/tour/wc` | 映射（WordCount） | `wc.Test` 用几句话测你的 WordCount，打印 PASS / FAIL |
| `reader` | `golang.org/x/tour/reader` | Reader（MyReader） | `reader.Validate` 检查你的 Reader 是不是一直读出 `'A'` |
| `tree` | `golang.org/x/tour/tree` | 等价二叉查找树（Walk、Same） | `tree.New(k)` 造一棵存着 k, 2k, …, 10k 的随机二叉查找树 |

- 来源：[golang/tour](https://github.com/golang/tour)，BSD 许可，许可证原文见同目录的 `LICENSE`。
- 改动：只删掉了 `package` 那行后面的导入路径注释（`// import "golang.org/x/tour/..."`），代码没改。
- 导入路径换成本仓库的：`github.com/cloudsmithy/cs-playground/go/tour/internal/tree`，其他同理。
- `internal` 目录下的包只能被 `go/tour/` 里的代码导入，这是 Go 的规则。
