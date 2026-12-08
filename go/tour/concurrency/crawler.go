// Fetcher、fakeFetcher 和 fetcher 数据来自 Go Tour（BSD 许可，见 ../internal/LICENSE）。
// Crawl 是 Tour 给的起点代码（串行、会重复抓），不是答案，练习就是改它。

package concurrency

import (
	"fmt"
)

// Fetcher 抓取网页的接口。
type Fetcher interface {
	// Fetch 返回 url 这个网页的内容，以及页面上找到的链接。
	Fetch(url string) (body string, urls []string, err error)
}

// Crawl 用 fetcher 从 url 开始递归地抓网页，最多往下抓 depth 层。
//
// 练习：Go Tour 并发第 10 页「Web 爬虫」，题目和提示见 README.md。
func Crawl(url string, depth int, fetcher Fetcher) {
	// TODO: 并行抓取网页。
	// TODO: 同一个 URL 不要抓两次。
	// 下面这个实现两件事都没做：
	if depth <= 0 {
		return
	}
	body, urls, err := fetcher.Fetch(url)
	if err != nil {
		fmt.Println(err)
		return
	}
	fmt.Printf("found: %s %q\n", url, body)
	for _, u := range urls {
		Crawl(u, depth-1, fetcher)
	}
	return
}

// fakeFetcher 是一个假的 Fetcher：不联网，返回写死的结果。
type fakeFetcher map[string]*fakeResult

type fakeResult struct {
	body string
	urls []string
}

// Fetch 在写死的数据里查 url，查不到就返回错误。
func (f fakeFetcher) Fetch(url string) (string, []string, error) {
	if res, ok := f[url]; ok {
		return res.body, res.urls, nil
	}
	return "", nil, fmt.Errorf("not found: %s", url)
}

// fetcher 是填好数据的 fakeFetcher：4 个网页，互相链接。
// https://golang.org/cmd/ 被链接了，但数据里没有，抓它会返回 not found。
var fetcher = fakeFetcher{
	"https://golang.org/": &fakeResult{
		"The Go Programming Language",
		[]string{
			"https://golang.org/pkg/",
			"https://golang.org/cmd/",
		},
	},
	"https://golang.org/pkg/": &fakeResult{
		"Packages",
		[]string{
			"https://golang.org/",
			"https://golang.org/cmd/",
			"https://golang.org/pkg/fmt/",
			"https://golang.org/pkg/os/",
		},
	},
	"https://golang.org/pkg/fmt/": &fakeResult{
		"Package fmt",
		[]string{
			"https://golang.org/",
			"https://golang.org/pkg/",
		},
	},
	"https://golang.org/pkg/os/": &fakeResult{
		"Package os",
		[]string{
			"https://golang.org/",
			"https://golang.org/pkg/",
		},
	},
}
