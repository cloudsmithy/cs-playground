package methods

import "io"

// 练习：rot13Reader（Tour 第 23 页）
//
// 题目和提示见 README.md 的「23. 练习：rot13Reader」。

// rot13Reader 包装另一个 io.Reader，读出来的字母都做一次 rot13 替换。
type rot13Reader struct {
	r io.Reader
}

// Read 让 *rot13Reader 实现 io.Reader：先从 rr.r 读进 b，再把 b 里读到的字母换掉。
// Tour 里是 io.Copy(os.Stdout, &r)，传的是指针，所以用指针接收者。
func (rr *rot13Reader) Read(b []byte) (int, error) {
	panic("TODO: 自己实现")
}
