package concurrency

import "github.com/cloudsmithy/cs-playground/go/tour/internal/tree"

// Walk 遍历二叉查找树 t，把树里所有的值按从小到大的顺序发送到 ch。
//
// 练习：Go Tour 并发第 7、8 页「等价二叉查找树」，题目和提示见 README.md。
func Walk(t *tree.Tree, ch chan int) {
	panic("TODO: 自己实现")
}

// Same 判断 t1 和 t2 两棵树存的值是不是同一个序列，要用 Walk 来实现。
//
// 比如 Same(tree.New(1), tree.New(1)) 是 true，Same(tree.New(1), tree.New(2)) 是 false。
func Same(t1, t2 *tree.Tree) bool {
	panic("TODO: 自己实现")
}
