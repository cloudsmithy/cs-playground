package methods

// 练习：错误（Tour 第 20 页）
//
// 题目和提示见 README.md 的「20. 练习：错误」。

// ErrNegativeSqrt 是对负数求平方根时返回的错误，值就是那个负数。
type ErrNegativeSqrt float64

// Error 让 ErrNegativeSqrt 实现 error 接口，
// 比如 ErrNegativeSqrt(-2) 的错误信息是 "cannot Sqrt negative number: -2"。
func (e ErrNegativeSqrt) Error() string {
	panic("TODO: 自己实现")
}

// Sqrt 求 x 的平方根。x 是负数时返回 0 和 ErrNegativeSqrt(x)，否则返回结果和 nil。
// 求平方根的部分用第 2 章练习里自己写的牛顿法。
func Sqrt(x float64) (float64, error) {
	panic("TODO: 自己实现")
}
