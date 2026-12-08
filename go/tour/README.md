# Go Tour 中文手把手教程

跟着官方的 [A Tour of Go](https://go.dev/tour)（中文版《[Go 语言之旅](https://tour.go-zh.org)》）一页一页学 Go。章节、顺序、练习都和 Tour 一致，每一页对应讲解里的一节，另外加了「和 Python 比」，方便从 Python 过来的人对照着理解。

## 章节

| 章 | 目录 | 内容 | 练习 |
|---|---|---|---|
| 1 | [basics](basics/README.md) | 包、变量和函数 | 无 |
| 2 | [flowcontrol](flowcontrol/README.md) | 流程控制：for、if、switch、defer | 1 道 |
| 3 | [moretypes](moretypes/README.md) | 更多类型：指针、结构体、数组、切片、映射、闭包 | 3 道 |
| 4 | [methods](methods/README.md) | 方法和接口：接收者、接口、错误、Reader、图像 | 5 道 |
| 5 | [generics](generics/README.md) | 泛型：类型参数、泛型类型 | 1 道（开放题） |
| 6 | [concurrency](concurrency/README.md) | 并发：goroutine、channel、select、互斥锁 | 2 道 |

## 怎么学

每一章按这个顺序来：

1. **读讲解**：章节目录里的 `README.md`。
2. **跑示例**：讲解里的代码都在 `example_test.go`，末尾的 `// Output:` 是真实输出。

   ```bash
   cd go
   go test ./tour/basics -v                          # 跑一章的全部示例
   go test ./tour/basics -v -run Example_imports     # 只跑一个
   ```

   想改着玩：改代码，同时改 `// Output:`，再跑 `go test`，对不上会打出实际输出。
3. **做练习**：练习文件里只有签名，函数体是 `panic("TODO: 自己实现")`，把它换成你的实现。题目和提示在讲解里，不给答案。
4. **写测试**：每道练习有一个空的 `xxx_test.go`，自己写测试验证。Go 的测试函数长这样：

   ```go
   func TestSqrt(t *testing.T) {
   	got := Sqrt(2)
   	if math.Abs(got-math.Sqrt(2)) > 1e-9 {
   		t.Errorf("Sqrt(2) = %v, want %v", got, math.Sqrt(2))
   	}
   }
   ```

   函数名以 `Test` 开头、参数是 `*testing.T`，`go test` 会自动找到它。没有 `assert`，不对的时候调用 `t.Errorf`（继续往下跑）或 `t.Fatalf`（立刻停）。

## 练习进度

做完一道勾一道。

| 章 | 练习 | 文件 | 状态 |
|---|---|---|---|
| 2 流程控制 | 循环与函数：牛顿法求平方根 `Sqrt` | `flowcontrol/sqrt.go` | [ ] |
| 3 更多类型 | 切片：生成图片 `Pic` | `moretypes/pic.go` | [ ] |
| | 映射：统计单词 `WordCount` | `moretypes/word_count.go` | [ ] |
| | 斐波那契闭包 `fibonacci` | `moretypes/fibonacci.go` | [ ] |
| 4 方法和接口 | Stringer：`IPAddr` 打印成点分十进制 | `methods/stringer.go` | [ ] |
| | 错误：负数开方返回 `ErrNegativeSqrt` | `methods/errors.go` | [ ] |
| | Reader：无限输出 `'A'` 的 `MyReader` | `methods/reader.go` | [ ] |
| | rot13Reader：包装另一个 Reader 做 rot13 | `methods/rot13_reader.go` | [ ] |
| | 图像：实现 `image.Image` 的 `Image` | `methods/image.go` | [ ] |
| 5 泛型 | 给泛型链表 `List[T]` 加功能 | `generics/list.go` | [ ] |
| 6 并发 | 等价二叉查找树：`Walk`、`Same` | `concurrency/tree.go` | [ ] |
| | Web 爬虫：并行抓取、不重复抓 `Crawl` | `concurrency/crawler.go` | [ ] |

## 辅助包

Tour 有几道练习要用 `golang.org/x/tour` 里的 `pic`、`wc`、`reader`、`tree`。这里原样复制了一份在 [internal/](internal/README.md)，不用联网下载，导入路径换成 `github.com/cloudsmithy/cs-playground/go/tour/internal/...`。

## 参考

- [A Tour of Go](https://go.dev/tour)；中文版《[Go 语言之旅](https://tour.go-zh.org)》
- Tour 的源码：[golang/website 的 _content/tour](https://github.com/golang/website/tree/master/_content/tour)，辅助包在 [golang/tour](https://github.com/golang/tour)
- [Effective Go](https://go.dev/doc/effective_go)、[Go 语言规范](https://go.dev/ref/spec)
