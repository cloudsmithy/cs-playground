# Go

仓库的 Go 部分，是一个独立的 Go module（`go.mod` 在这个目录），Go 1.25，只用标准库。

- [tour/](tour/README.md)：Go Tour 的中文手把手教程，章节和官方 Tour 一致，带示例和练习骨架。

## 常用命令

都在 `go/` 目录里跑：

```bash
go test ./...          # 跑全部测试和示例
go test ./tour/basics -v   # 跑一章，-v 显示每个示例
go vet ./...           # 静态检查
gofmt -l .             # 列出没格式化的文件，gofmt -w . 直接改
```

提交时 pre-commit 会自动跑 `gofmt`、`go vet`、`go test`（只在 `go/` 下有改动时跑）。

## 约定

- 格式以 `gofmt` 为准，命名按 Go 的习惯：导出的名字首字母大写，驼峰。
- 注释用中文。
- 练习的实现和测试自己写。
- 不加外部依赖：Tour 要用的辅助包已经复制在 `tour/internal/` 里。
