package generics

// List 是一个单链表，节点里可以存任意类型的值，T 是值的类型。
//
// 这是 Go Tour 原样给出的定义。next 指向下一个节点，最后一个节点的 next 是 nil；
// val 是这个节点存的值。练习是给它加些功能，见 README.md 的「2. 泛型类型」。
type List[T any] struct {
	next *List[T]
	val  T
}
