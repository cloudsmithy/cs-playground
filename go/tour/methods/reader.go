package methods

// 练习：Reader（Tour 第 22 页）
//
// 题目和提示见 README.md 的「22. 练习：Reader」。

// MyReader 是一个无限产生字节 'A' 的 Reader。
type MyReader struct{}

// Read 让 MyReader 实现 io.Reader：把 b 填满 'A'，返回填了多少个字节。
// 它永远读不完，所以不会返回 io.EOF。
func (MyReader) Read(b []byte) (int, error) {
	panic("TODO: 自己实现")
}
