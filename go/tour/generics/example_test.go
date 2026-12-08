package generics_test

import "fmt"

// ---------- 1. 类型参数 ----------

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

// 类型参数一般由编译器从实参推出来，也可以在方括号里明确写出来。
func Example_explicitTypeArgument() {
	fmt.Println(Index[float64]([]float64{1.5, 2.5}, 2.5))
	// Output: 1
}

// ---------- 2. 泛型类型 ----------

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
