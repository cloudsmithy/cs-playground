package moretypes_test

import (
	"fmt"
	"math"
	"strings"
)

// ---------- 1. 指针 ----------

// &i 取 i 的地址，*p 读写 p 指向的值。
func Example_pointers() {
	i, j := 42, 2701

	// p 指向 i
	p := &i
	// 通过指针读 i
	fmt.Println(*p)
	// 通过指针改 i
	*p = 21
	fmt.Println(i)

	// p 改成指向 j
	p = &j
	// 通过指针把 j 除以 37
	*p = *p / 37
	fmt.Println(j)
	// Output:
	// 42
	// 21
	// 73
}

// 指针本身的值是内存地址，每次运行都可能不同，所以这个示例不写 Output，只编译不运行。
func Example_pointerAddress() {
	i := 42
	p := &i
	fmt.Println(p)
}

// ---------- 2. 结构体 ----------

// Vertex 是平面上的一个点。
type Vertex struct {
	X int
	Y int
}

func Example_structs() {
	fmt.Println(Vertex{1, 2})
	// Output: {1 2}
}

// ---------- 3. 结构体字段 ----------

func Example_structFields() {
	v := Vertex{1, 2}
	v.X = 4
	fmt.Println(v.X)
	// Output: 4
}

// ---------- 4. 结构体指针 ----------

// 通过指针访问字段可以直接写 p.X，不用写 (*p).X。
func Example_structPointers() {
	v := Vertex{1, 2}
	p := &v
	p.X = 1e9
	fmt.Println(v)
	// Output: {1000000000 2}
}

// ---------- 5. 结构体字面量 ----------

var (
	// 类型是 Vertex
	v1 = Vertex{1, 2}
	// 只给 X，Y 是零值 0
	v2 = Vertex{X: 1}
	// X、Y 都是 0
	v3 = Vertex{}
	// 类型是 *Vertex
	p = &Vertex{1, 2}
)

func Example_structLiterals() {
	fmt.Println(v1, p, v2, v3)
	// Output: {1 2} &{1 2} {1 0} {0 0}
}

// ---------- 6. 数组 ----------

// 数组的长度是类型的一部分，[2]string 和 [3]string 是两种类型。
func Example_arrays() {
	var a [2]string
	a[0] = "Hello"
	a[1] = "World"
	fmt.Println(a[0], a[1])
	fmt.Println(a)

	primes := [6]int{2, 3, 5, 7, 11, 13}
	fmt.Println(primes)
	// Output:
	// Hello World
	// [Hello World]
	// [2 3 5 7 11 13]
}

// 数组是值：赋值、传参都会复制一整份。
func Example_arraysAreValues() {
	a := [3]int{1, 2, 3}
	b := a
	b[0] = 100
	fmt.Println(a, b)
	// Output: [1 2 3] [100 2 3]
}

// ---------- 7. 切片 ----------

// a[low:high] 取下标 low 到 high-1 的元素，左闭右开。
func Example_slices() {
	primes := [6]int{2, 3, 5, 7, 11, 13}

	var s []int = primes[1:4]
	fmt.Println(s)
	// Output: [3 5 7]
}

// ---------- 8. 切片就像数组的引用 ----------

// 切片不存数据，改切片的元素就是改底层数组，共享同一个数组的切片都能看到。
func Example_slicesShareArray() {
	names := [4]string{
		"John",
		"Paul",
		"George",
		"Ringo",
	}
	fmt.Println(names)

	a := names[0:2]
	b := names[1:3]
	fmt.Println(a, b)

	b[0] = "XXX"
	fmt.Println(a, b)
	fmt.Println(names)
	// Output:
	// [John Paul George Ringo]
	// [John Paul] [Paul George]
	// [John XXX] [XXX George]
	// [John XXX George Ringo]
}

// ---------- 9. 切片字面量 ----------

// []int{...} 先建一个数组，再返回引用它的切片。
func Example_sliceLiterals() {
	q := []int{2, 3, 5, 7, 11, 13}
	fmt.Println(q)

	r := []bool{true, false, true, true, false, true}
	fmt.Println(r)

	s := []struct {
		i int
		b bool
	}{
		{2, true},
		{3, false},
		{5, true},
		{7, true},
		{11, false},
		{13, true},
	}
	fmt.Println(s)
	// Output:
	// [2 3 5 7 11 13]
	// [true false true true false true]
	// [{2 true} {3 false} {5 true} {7 true} {11 false} {13 true}]
}

// ---------- 10. 切片的默认上下界 ----------

// 下界默认 0，上界默认切片长度。
func Example_sliceDefaults() {
	s := []int{2, 3, 5, 7, 11, 13}

	s = s[1:4]
	fmt.Println(s)

	s = s[:2]
	fmt.Println(s)

	s = s[1:]
	fmt.Println(s)
	// Output:
	// [3 5 7]
	// [3 5]
	// [5]
}

// ---------- 11. 切片的长度和容量 ----------

func printSlice(s []int) {
	fmt.Printf("len=%d cap=%d %v\n", len(s), cap(s), s)
}

func Example_sliceLenCap() {
	s := []int{2, 3, 5, 7, 11, 13}
	printSlice(s)

	// 截成长度 0
	s = s[:0]
	printSlice(s)

	// 再把长度扩回 4：只要不超过容量就行
	s = s[:4]
	printSlice(s)

	// 去掉前两个，容量也跟着少 2
	s = s[2:]
	printSlice(s)
	// Output:
	// len=6 cap=6 [2 3 5 7 11 13]
	// len=0 cap=6 []
	// len=4 cap=6 [2 3 5 7]
	// len=2 cap=4 [5 7]
}

// ---------- 12. nil 切片 ----------

func Example_nilSlices() {
	var s []int
	fmt.Println(s, len(s), cap(s))
	if s == nil {
		fmt.Println("nil!")
	}
	// Output:
	// [] 0 0
	// nil!
}

// nil 切片和空切片打印出来一样，长度都是 0，但只有前者 == nil。
func Example_nilVsEmpty() {
	var a []int
	b := []int{}
	fmt.Println(a, b, len(a), len(b))
	fmt.Println(a == nil, b == nil)
	// Output:
	// [] [] 0 0
	// true false
}

// ---------- 13. 用 make 创建切片 ----------

func printNamedSlice(s string, x []int) {
	fmt.Printf("%s len=%d cap=%d %v\n",
		s, len(x), cap(x), x)
}

func Example_makingSlices() {
	a := make([]int, 5)
	printNamedSlice("a", a)

	b := make([]int, 0, 5)
	printNamedSlice("b", b)

	c := b[:2]
	printNamedSlice("c", c)

	d := c[2:5]
	printNamedSlice("d", d)
	// Output:
	// a len=5 cap=5 [0 0 0 0 0]
	// b len=0 cap=5 []
	// c len=2 cap=5 [0 0]
	// d len=3 cap=3 [0 0 0]
}

// ---------- 14. 切片的切片 ----------

func Example_slicesOfSlices() {
	// 井字棋棋盘
	board := [][]string{
		{"_", "_", "_"},
		{"_", "_", "_"},
		{"_", "_", "_"},
	}

	// 两个人轮流下
	board[0][0] = "X"
	board[2][2] = "O"
	board[1][2] = "X"
	board[1][0] = "O"
	board[0][2] = "X"

	for i := 0; i < len(board); i++ {
		fmt.Printf("%s\n", strings.Join(board[i], " "))
	}
	// Output:
	// X _ X
	// O _ X
	// _ _ O
}

// ---------- 15. 向切片追加元素 ----------

// append 返回新的切片，一定要接住返回值；容量不够时会换一个更大的底层数组。
func Example_append() {
	var s []int
	printSlice(s)

	// nil 切片也能 append
	s = append(s, 0)
	printSlice(s)

	// 切片按需变长
	s = append(s, 1)
	printSlice(s)

	// 一次可以追加好几个
	s = append(s, 2, 3, 4)
	printSlice(s)
	// Output:
	// len=0 cap=0 []
	// len=1 cap=1 [0]
	// len=2 cap=2 [0 1]
	// len=5 cap=6 [0 1 2 3 4]
}

// 容量够时 append 写进原来的底层数组，会改到共享它的切片；
// 容量不够换了新数组以后，两边就不再共享。
func Example_appendSharing() {
	base := []int{1, 2, 3, 4}
	s := base[:2]
	fmt.Println(len(s), cap(s))

	// 容量还有 4，直接写进 base 的第 3 个位置
	s = append(s, 99)
	fmt.Println(base, s)

	// 再追加 3 个，超过容量 4，换了新数组
	s = append(s, 100, 101, 102)
	s[0] = -1
	fmt.Println(base, s)
	// Output:
	// 2 4
	// [1 2 99 4] [1 2 99]
	// [1 2 99 4] [-1 2 99 100 101 102]
}

// ---------- 16. range ----------

var pow = []int{1, 2, 4, 8, 16, 32, 64, 128}

// range 每轮给两个值：下标和那个元素的副本。
func Example_range() {
	for i, v := range pow {
		fmt.Printf("2**%d = %d\n", i, v)
	}
	// Output:
	// 2**0 = 1
	// 2**1 = 2
	// 2**2 = 4
	// 2**3 = 8
	// 2**4 = 16
	// 2**5 = 32
	// 2**6 = 64
	// 2**7 = 128
}

// ---------- 17. range（续） ----------

// 不要的值用 _ 丢掉；只要下标可以只写一个变量。
func Example_rangeContinued() {
	pow := make([]int, 10)
	for i := range pow {
		// 等于 2 的 i 次方
		pow[i] = 1 << uint(i)
	}
	for _, value := range pow {
		fmt.Printf("%d\n", value)
	}
	// Output:
	// 1
	// 2
	// 4
	// 8
	// 16
	// 32
	// 64
	// 128
	// 256
	// 512
}

// ---------- 19. 映射 ----------

// LatLong 是一个经纬度。Tour 里也叫 Vertex，这里和上面的 Vertex 同在一个包，换个名字。
type LatLong struct {
	Lat, Long float64
}

var m map[string]LatLong

func Example_maps() {
	m = make(map[string]LatLong)
	m["Bell Labs"] = LatLong{
		40.68433, -74.39967,
	}
	fmt.Println(m["Bell Labs"])
	// Output: {40.68433 -74.39967}
}

// ---------- 20. 映射字面量 ----------

func Example_mapLiterals() {
	m := map[string]LatLong{
		"Bell Labs": LatLong{
			40.68433, -74.39967,
		},
		"Google": LatLong{
			37.42202, -122.08408,
		},
	}
	fmt.Println(m)
	// Output: map[Bell Labs:{40.68433 -74.39967} Google:{37.42202 -122.08408}]
}

// ---------- 21. 映射字面量（续） ----------

// 值的类型名可以省略，Go 从映射的类型知道它是 LatLong。
func Example_mapLiteralsContinued() {
	m := map[string]LatLong{
		"Bell Labs": {40.68433, -74.39967},
		"Google":    {37.42202, -122.08408},
	}
	fmt.Println(m)
	// Output: map[Bell Labs:{40.68433 -74.39967} Google:{37.42202 -122.08408}]
}

// ---------- 22. 修改映射 ----------

func Example_mutatingMaps() {
	m := make(map[string]int)

	m["Answer"] = 42
	fmt.Println("The value:", m["Answer"])

	m["Answer"] = 48
	fmt.Println("The value:", m["Answer"])

	delete(m, "Answer")
	fmt.Println("The value:", m["Answer"])

	v, ok := m["Answer"]
	fmt.Println("The value:", v, "Present?", ok)
	// Output:
	// The value: 42
	// The value: 48
	// The value: 0
	// The value: 0 Present? false
}

// ---------- 24. 函数值 ----------

// 函数也是值：可以赋给变量、当参数传、当返回值。
func compute(fn func(float64, float64) float64) float64 {
	return fn(3, 4)
}

func Example_functionValues() {
	hypot := func(x, y float64) float64 {
		return math.Sqrt(x*x + y*y)
	}
	fmt.Println(hypot(5, 12))

	fmt.Println(compute(hypot))
	fmt.Println(compute(math.Pow))
	// Output:
	// 13
	// 5
	// 81
}

// ---------- 25. 函数闭包 ----------

// adder 返回的函数「记住」了自己的 sum，每个闭包各有一份。
func adder() func(int) int {
	sum := 0
	return func(x int) int {
		sum += x
		return sum
	}
}

func Example_functionClosures() {
	pos, neg := adder(), adder()
	for i := 0; i < 10; i++ {
		fmt.Println(
			pos(i),
			neg(-2*i),
		)
	}
	// Output:
	// 0 0
	// 1 -2
	// 3 -6
	// 6 -12
	// 10 -20
	// 15 -30
	// 21 -42
	// 28 -56
	// 36 -72
	// 45 -90
}
