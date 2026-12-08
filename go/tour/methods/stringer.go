package methods

// 练习：Stringer（Tour 第 18 页）
//
// 题目和提示见 README.md 的「18. 练习：Stringer」。

// IPAddr 是一个 IPv4 地址，4 个字节。
type IPAddr [4]byte

// String 让 IPAddr 实现 fmt.Stringer，打印成点分十进制的样子，
// 比如 IPAddr{1, 2, 3, 4} 打印成 "1.2.3.4"。
func (ip IPAddr) String() string {
	panic("TODO: 自己实现")
}
