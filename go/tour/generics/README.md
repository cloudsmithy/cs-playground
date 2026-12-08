# 第 5 章 泛型

对应 Go Tour 的 [Generics](https://go.dev/tour/generics/1)（中文版《Go 语言之旅》：[泛型](https://tour.go-zh.org/generics/1)）。

Go 1.18 开始支持泛型：同一份代码，可以用在不同的类型上。这一章很短，只有两页：**泛型函数**（类型参数）和**泛型类型**。第 2 页有一道开放式的练习：给一个泛型单链表加功能。

示例代码都在 [example_test.go](example_test.go)，练习用的链表在 [list.go](list.go)。

```bash
cd go
# 跑这一章全部示例
go test ./tour/generics -v
# 只跑一个示例
go test ./tour/generics -v -run Example_typeParameters
```

---

## 1. 类型参数

[Tour 第 1 页](https://go.dev/tour/generics/1)

函数名后面、参数列表前面加一对**方叉号** `[...]`，里面写**类型参数**，函数就能用在多种类型上：

```go
func Index[T comparable](s []T, x T) int
```

这句读作：`s` 是元素类型为 `T` 的切片，`x` 也是 `T` 类型；`T` 可以是任何满足 `comparable` 约束的类型。

- `T` 是类型参数的名字，和普通参数一样随便起，习惯用一个大写字母。
- `comparable` 是**约束**（constraint），规定 T 能是哪些类型。`comparable` 是 Go 内置的约束，表示「值能用 `==` 和 `!=` 比较」。

```go
// Index 返回 x 在 s 里的下标，找不到返回 -1。
// T 是类型参数，约束 comparable 表示 T 的值能用 == 和 != 比较。
func Index[T comparable](s []T, x T) int {
	for i, v := range s {
		// v 和 x 都是 T 类型，T 满足 comparable，所以这里能用 ==
		if v == x {
			return i
		}
	}
	return -1
}

func Example_typeParameters() {
	// Index 能用在 int 切片上
	si := []int{10, 20, 15, -10}
	fmt.Println(Index(si, 15))

	// 也能用在 string 切片上
	ss := []string{"foo", "bar", "baz"}
	fmt.Println(Index(ss, "hello"))
	// Output:
	// 2
	// -1
}
```

（`[]int{...}` 是切片，`for i, v := range s` 是遍历切片，都在第 3 章讲。）

调用时一般**不用写 T 是什么**，编译器从实参推出来：`Index(si, 15)` 里 si 是 `[]int`，所以 T 是 int。也可以在方括号里明确写出来：

```go
func Example_explicitTypeArgument() {
	fmt.Println(Index[float64]([]float64{1.5, 2.5}, 2.5))
	// Output: 1
}
```

推不出来的时候就必须写。比如 T 只出现在返回值里、参数里没有：

```go
func Zero[T any]() T {
	var z T
	return z
}
```

直接调用 `Zero()`：

```
./main.go:6:23: in call to Zero, cannot infer T (declared at ./main.go:2:11)
```

要写成 `Zero[int]()`。

### 约束管得住什么

**约束决定了函数里能对 T 做什么。** 把 `comparable` 换成 `any`（「什么类型都行」），函数里的 `v == x` 就编译不过了，因为不是所有类型都能比较：

```
./main.go:4:6: invalid operation: v == x (incomparable types in type set)
```

反过来，传进去的类型不满足约束也不行。切片本身不能用 `==` 比较，所以 `[]int` 不满足 `comparable`，拿一个「切片的切片」调用 Index：

```
./main.go:12:7: []int does not satisfy comparable
```

T 在一次调用里只能是**一个**类型。`Index([]int{1, 2}, "a")`，s 说 T 是 int，x 却是字符串：

```
./main.go:3:38: cannot use "a" (untyped string constant) as int value in argument to Index
```

**和 Python 比**：

- 写法很像 Python 3.12 的 `def index[T](s: list[T], x: T) -> int:`。区别在于 Python 的类型参数只给 mypy 这类检查工具看，运行时不管；Go 的类型参数是编译器强制检查的。
- Python 不需要 `comparable` 这种约束：Python 里任何对象都能 `==`（默认比的是是不是同一个对象）。Go 里能用 `==` 的类型是有限的：数字、字符串、布尔、指针、由它们组成的数组和结构体可以；**切片、映射、函数不行**。这个范围和「能不能当映射的键」差不多，有点像 Python 里「能不能当 dict 的键」（hashable）：list 不能当键，Go 的切片也不满足 comparable。
- 本仓库 Python 部分的 `class OrderedList[T: Comparable]` 用的 `Comparable`（见 `src/data_structures/comparable.py`），作用就和 Go 的约束一样：规定 T 必须支持 `<`。Go 里对应的约束是标准库的 [`cmp.Ordered`](https://pkg.go.dev/cmp#Ordered)。

## 2. 泛型类型

[Tour 第 2 页](https://go.dev/tour/generics/2)

除了泛型函数，**类型也可以带类型参数**，适合用来写通用的数据结构。

先看一个最简单的：

```go
// Pair 是一个泛型类型：两个值，类型都是 T。
// 用的时候要写明 T 是什么，比如 Pair[int]、Pair[string]。
type Pair[T any] struct {
	First, Second T
}

func Example_genericTypes() {
	p := Pair[int]{First: 1, Second: 2}
	q := Pair[string]{First: "a", Second: "b"}
	fmt.Println(p, q)
	fmt.Printf("%T\n%T\n", p, q)
	// Output:
	// {1 2} {a b}
	// generics_test.Pair[int]
	// generics_test.Pair[string]
}
```

（`struct` 是结构体，第 3 章讲；`Pair[int]{First: 1, Second: 2}` 是结构体字面量。）

- `any` 是约束，意思是「任何类型都行」，它其实就是空接口 `interface{}` 的别名，第 4 章讲接口时会看到。
- 用泛型类型时**要写明类型参数**：`Pair[int]`、`Pair[string]`。只写 `Pair` 不行，比如 `var l List`：

  ```
  ./main.go:7:8: cannot use generic type List[T any] without instantiation
  ```

- `%T` 打出来是 `Pair[int]` 和 `Pair[string]`：它们是两个不同的类型，`Pair[int]` 的值不能赋给 `Pair[string]` 的变量。

Tour 这一页给的是一个泛型单链表：

```go
// List 是一个单链表，节点里可以存任意类型的值，T 是值的类型。
type List[T any] struct {
	next *List[T]
	val  T
}
```

- 每个 `List[T]` 其实是一个**节点**：`val` 是这个节点存的值，`next` 是指向下一个节点的指针（`*List[T]`，第 3 章讲指针），最后一个节点的 `next` 是 `nil`。
- 注意 `next` 的类型是 `*List[T]`，不是 `*List`：类型自己引用自己的时候，也要带上类型参数。
- 这就是本仓库 Python 部分 `UnorderedList` 用的那种单链表，`Node` 的 `data` 对应这里的 `val`，`next` 还叫 `next`。

**和 Python 比**：Python 部分的 `class Stack[T]:`、`class Node[T]:` 就是 Python 3.12 的泛型类写法，和 Go 的 `type List[T any] struct` 是同一个意思。区别还是那条：Python 运行时不检查 T，`Stack[int]` 里塞进一个字符串照样能跑，只有 mypy 会报；Go 编译就过不了。

### 练习：给链表加功能

[Tour 第 2 页](https://go.dev/tour/generics/2)

**题目**：Tour 原文只有一句：「作为练习，给这个链表实现加些功能。」没有规定具体做什么。

**骨架**：[list.go](list.go) 里的 `List[T]`，只有类型定义，没有方法。方法签名由你自己定。

**可以做的方向**（挑几个做，不用全做）：

- **往后追加一个值**：走到最后一个节点，在它后面挂一个新节点。
- **求长度**：从头走到尾，数有几个节点。
- **转成字符串**：把所有值按顺序拼起来，比如 `1 -> 2 -> 3`，方便打印出来看。
- **查找**：有没有某个值、在第几个。

**提示**：

- 给泛型类型写方法，接收者要带上类型参数：`func (l *List[T]) 方法名(...) ...`。方法本身**不能**再声明新的类型参数，只能用类型上已有的 T。（方法在第 4 章细讲，可以学完第 4 章再回来做。）
- 「查找」要用 `==` 比较值，可 `List[T any]` 的约束是 `any`，不能比较，第 1 节的报错就是这个。想一想：是把约束改成 `comparable`，还是把查找写成一个单独的泛型函数？
- 「转成字符串」：任意类型的值都能用 `fmt.Sprint(v)` 变成字符串。
- 一个链表从哪里开始？这里没有 Python `UnorderedList` 那样单独存 `head` 的外壳，第一个节点本身就代表整个链表。空链表怎么表示，自己决定，想清楚再写。
- 做的时候可以对照本仓库 Python 部分的 `UnorderedList`：`append`、`size` 的思路是一样的，第一次写 Python 版时踩过的坑（循环条件用 `current` 还是 `current.next`、空列表）这里一样会遇到，见 `docs/review.md`。

**怎么验证**：在 [list_test.go](list_test.go) 里自己写测试，`Test` 开头的函数，参数 `t *testing.T`，结果不对就 `t.Errorf`。至少测空链表、一个元素、多个元素。

```bash
cd go
go test ./tour/generics -v
```

---

## 这一章要记住的

| 规矩 | 违反了会怎样 |
|---|---|
| 类型参数写在方括号里，放在函数名（或类型名）后面：`func F[T 约束](...)`、`type L[T 约束] struct` | — |
| 约束决定函数里能对 T 做什么，`any` 什么都不保证，要用 `==` 得是 `comparable` | `invalid operation: v == x (incomparable types in type set)` |
| 切片、映射、函数不满足 `comparable` | `[]int does not satisfy comparable` |
| 一次调用里 T 只能是一个类型 | `cannot use "a" (untyped string constant) as int value` |
| 类型参数一般能推出来，推不出来就要写 `F[int]()` | `cannot infer T` |
| 泛型类型用的时候必须写明类型参数：`List[int]` | `cannot use generic type List[T any] without instantiation` |

下一章：[第 6 章 并发](../concurrency/README.md)。

## 参考

- Go Tour：[Generics](https://go.dev/tour/generics/1)；中文版：[泛型](https://tour.go-zh.org/generics/1)
- Go 官方教程：[Tutorial: Getting started with generics](https://go.dev/doc/tutorial/generics)
- Go 官方博客：[An Introduction To Generics](https://go.dev/blog/intro-generics)、[When To Use Generics](https://go.dev/blog/when-generics)
- Go 语言规范：[Type parameter declarations](https://go.dev/ref/spec#Type_parameter_declarations)、[Type constraints](https://go.dev/ref/spec#Type_constraints)、[Comparison operators](https://go.dev/ref/spec#Comparison_operators)
- 标准库：[cmp.Ordered](https://pkg.go.dev/cmp#Ordered)
- Python 官方文档：[泛型（PEP 695 的类型参数语法）](https://docs.python.org/3/reference/compound_stmts.html#type-params)
