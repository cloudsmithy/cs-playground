# 第 3 章 更多类型：结构体、切片和映射

对应 Go Tour 的 [More types: structs, slices, and maps](https://go.dev/tour/moretypes/1)（中文版《Go 语言之旅》：[更多类型：结构体、切片和映射](https://tour.go-zh.org/moretypes/1)）。

这一章学 Go 里装数据的几种类型：指针、结构体、数组、切片、映射，最后讲函数值和闭包。**这是和 Python 差别最大的一章**，尤其是切片：长得像 Python 的列表切片，行为完全不一样。有三道练习。

示例代码都在 [example_test.go](example_test.go)。每个示例末尾的 `// Output:` 注释就是真实输出，`go test` 会逐字核对，对不上就报错。

```bash
cd go
# 跑这一章全部示例，-v 显示每个示例的名字
go test ./tour/moretypes -v -run Example
# 只跑一个示例
go test ./tour/moretypes -v -run Example_append
```

> 想自己改着玩：改示例里的代码，同时把 `// Output:` 改成你预期的输出，再跑 `go test`。对了就 PASS，不对它会把实际输出打出来（`got:` 和 `want:`）。

练习：

| 练习 | Tour 页 | 骨架 | 测试 |
|---|---|---|---|
| 切片 `Pic` | [第 18 页](https://go.dev/tour/moretypes/18) | [pic.go](pic.go) | [pic_test.go](pic_test.go) |
| 映射 `WordCount` | [第 23 页](https://go.dev/tour/moretypes/23) | [word_count.go](word_count.go) | [word_count_test.go](word_count_test.go) |
| 斐波那契闭包 `fibonacci` | [第 26 页](https://go.dev/tour/moretypes/26) | [fibonacci.go](fibonacci.go) | [fibonacci_test.go](fibonacci_test.go) |

骨架的函数体是 `panic("TODO: 自己实现")`，换成你的实现；测试文件只有一行占位，测试也自己写。

---

## 1. 指针

[Tour 第 1 页](https://go.dev/tour/moretypes/1)

指针存的是一个值的**内存地址**。

- 类型 `*T` 是「指向 T 的指针」，零值是 `nil`。
- `&i` 取变量 i 的地址，得到一个指向 i 的指针。
- `*p` 读写 p 指向的那个值，叫「解引用」（dereference）。

```go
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
```

`*p = 21` 改的是 i 本身，所以接着打印 i 是 21。2701 / 37 = 73。

直接打印指针，看到的是地址：

```go
// 指针本身的值是内存地址，每次运行都可能不同，所以这个示例不写 Output，只编译不运行。
func Example_pointerAddress() {
	i := 42
	p := &i
	fmt.Println(p)
}
```

两点和 C 不一样：

1. **没有指针运算**。`p++` 编译不过：

   ```
   ./main.go:2:32: invalid operation: p++ (non-numeric type *int)
   ```

2. 对 nil 指针解引用，运行时 panic：

   ```
   panic: runtime error: invalid memory address or nil pointer dereference
   [signal SIGSEGV: segmentation violation code=0x2 addr=0x0 pc=0x104371470]
   ```

**和 Python 比**：Python 没有显式的指针，但**每个变量其实都是引用**：`y = x` 之后 x、y 是同一个对象，改 `y[0]` 会影响 x。Go 反过来：**默认是复制值**，想共享就要显式用指针。

```python
x = [1, 2, 3]
y = x
y[0] = 100
print(x, y)  # [100, 2, 3] [100, 2, 3]
```

Go 里 `b := a` 会不会复制，取决于 a 是什么类型，后面讲数组和切片时会看到两种情况都有。

## 2. 结构体

[Tour 第 2 页](https://go.dev/tour/moretypes/2)

结构体（struct）就是一组字段（field）。

```go
// Vertex 是平面上的一个点。
type Vertex struct {
	X int
	Y int
}

func Example_structs() {
	fmt.Println(Vertex{1, 2})
	// Output: {1 2}
}
```

`type 名字 struct { ... }` 定义一个新类型。字段名首字母大写，包外也能访问（和第 1 章的导出规则一样）。

**和 Python 比**：最接近的是 `@dataclass`：

```python
from dataclasses import dataclass


@dataclass
class Vertex:
    X: int
    Y: int
```

区别是 Go 的结构体只有数据，方法另外定义（第 4 章讲），也没有继承。

## 3. 结构体字段

[Tour 第 3 页](https://go.dev/tour/moretypes/3)

用点号访问字段：

```go
func Example_structFields() {
	v := Vertex{1, 2}
	v.X = 4
	fmt.Println(v.X)
	// Output: 4
}
```

## 4. 结构体指针

[Tour 第 4 页](https://go.dev/tour/moretypes/4)

有一个结构体指针 p，访问字段本来要写 `(*p).X`，太啰嗦，Go 允许直接写 `p.X`：

```go
func Example_structPointers() {
	v := Vertex{1, 2}
	p := &v
	p.X = 1e9
	fmt.Println(v)
	// Output: {1000000000 2}
}
```

通过 p 改的就是 v 本身。`1e9` 是无类型常量，正好是整数 1000000000，可以赋给 int（第 1 章「数值常量」）。

## 5. 结构体字面量

[Tour 第 5 页](https://go.dev/tour/moretypes/5)

几种写法：

```go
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
```

- 按顺序给值：`Vertex{1, 2}`，每个字段都要给。
- 按名字给值：`Vertex{X: 1}`，没给的字段是零值，顺序随意。字段多的结构体推荐这种写法，加了新字段也不用改。
- 前面加 `&`：直接得到指向新结构体的指针。打印指针时 fmt 会显示成 `&{1 2}`，而不是地址。

## 6. 数组

[Tour 第 6 页](https://go.dev/tour/moretypes/6)

`[n]T` 是有 n 个 T 的数组。**长度是类型的一部分**，数组不能改长度。

```go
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
```

长度是类型的一部分，所以 `[2]int` 和 `[3]int` 是两种类型，不能互相赋值：

```
./main.go:2:47: cannot use b (variable of type [3]int) as [2]int value in assignment
```

下标越界，如果下标是常量，编译时就能发现：

```
./main.go:3:51: invalid argument: index 5 out of bounds [0:3]
```

**数组是值**：赋值、传参都会把整个数组复制一份。

```go
// 数组是值：赋值、传参都会复制一整份。
func Example_arraysAreValues() {
	a := [3]int{1, 2, 3}
	b := a
	b[0] = 100
	fmt.Println(a, b)
	// Output: [1 2 3] [100 2 3]
}
```

改 b 不影响 a。这一点和 Python 的列表正好相反（第 1 节的例子里，`y = x` 后改 y 会影响 x）。

实际写代码很少直接用数组，用的都是下一节的切片。

## 7. 切片

[Tour 第 7 页](https://go.dev/tour/moretypes/7)

`[]T` 是元素类型为 T 的切片（slice），**不写长度**。切片的大小可以变，是 Go 里最常用的「列表」。

从数组取一段得到切片：`a[low:high]`，取下标 low 到 high−1 的元素，**左闭右开**，和 Python 一样。

```go
// a[low:high] 取下标 low 到 high-1 的元素，左闭右开。
func Example_slices() {
	primes := [6]int{2, 3, 5, 7, 11, 13}

	var s []int = primes[1:4]
	fmt.Println(s)
	// Output: [3 5 7]
}
```

## 8. 切片就像数组的引用

[Tour 第 8 页](https://go.dev/tour/moretypes/8)

**切片自己不存数据**，它只是底层数组某一段的「视图」。改切片的元素，改的就是底层数组；共享同一个数组的其他切片也会看到。

```go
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
```

`b[0]` 和 `a[1]` 是底层数组的同一个位置 `names[1]`，所以改了 b，a 和 names 都跟着变。

**和 Python 比**：这是最容易踩的坑。**Python 的列表切片会复制一份新列表**，改它不影响原来的：

```python
a = [1, 2, 3, 4]
b = a[0:2]
b[0] = 99
print(a, b)  # [1, 2, 3, 4] [99, 2]
```

同样的操作在 Go 里，a 会变成 `[99 2 3 4]`。要在 Go 里得到独立的副本，用 `copy` 或 `append([]int(nil), s...)` 复制一份。

## 9. 切片字面量

[Tour 第 9 页](https://go.dev/tour/moretypes/9)

切片字面量就是不写长度的数组字面量：`[]int{2, 3, 5}` 会先建一个数组，再返回引用它的切片。

```go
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
```

- `s` 的元素类型是一个没起名字的结构体（匿名结构体）：临时用一下、不值得单独定义类型时可以这样写。
- 元素的类型名可以省略：写 `{2, true}` 就行，不用每个都写 `struct{i int; b bool}{2, true}`。

## 10. 切片的默认上下界

[Tour 第 10 页](https://go.dev/tour/moretypes/10)

下界默认是 0，上界默认是切片的长度。对 `var a [10]int` 来说，这几个是一样的：

```go
a[0:10]
a[:10]
a[0:]
a[:]
```

```go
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
```

注意每一步都是在**上一步的结果**上再切：`s[:2]` 是 `[3 5 7]` 的前两个。

**和 Python 比**：Go 不支持负数下标（没有 `s[-1]`），也没有步长（没有 `s[::2]`）。取最后一个写 `s[len(s)-1]`。

## 11. 切片的长度和容量

[Tour 第 11 页](https://go.dev/tour/moretypes/11)

切片有两个数：

- **长度** `len(s)`：切片里有几个元素。
- **容量** `cap(s)`：从切片的第一个元素算起，到**底层数组的末尾**一共有几个位置。

```go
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
```

- `s[:0]` 长度变成 0，但底层数组还在，容量还是 6，所以 `s[:4]` 又能把元素「找回来」。
- `s[2:]` 把起点往后挪了两格，前面那两个位置就再也回不去了，容量从 6 变成 4。
- 往后扩不能超过容量，超过了运行时 panic：

  ```
  panic: runtime error: slice bounds out of range [:6] with capacity 5
  ```

可以把切片想成三样东西：指向底层数组某个位置的指针、长度、容量。

## 12. nil 切片

[Tour 第 12 页](https://go.dev/tour/moretypes/12)

切片的零值是 `nil`：长度、容量都是 0，没有底层数组。

```go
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
```

nil 切片和空切片 `[]int{}` 打印出来一样，长度都是 0，但只有 nil 切片 `== nil`：

```go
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
```

平时判断「切片是不是空的」用 `len(s) == 0`，两种都对；别用 `s == nil`。

**和 Python 比**：Python 的 `None` 和空列表 `[]` 是两回事，`len(None)` 会报错。Go 的 nil 切片能直接 `len`、`range`、`append`，用起来和空切片一样，所以 Go 里经常直接 `var s []int` 起步。

## 13. 用 make 创建切片

[Tour 第 13 页](https://go.dev/tour/moretypes/13)

`make([]T, len, cap)` 创建一个指定长度和容量的切片，元素都是零值。不写 cap 时容量等于长度。

```go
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
```

- `b` 长度 0、容量 5：先把空间留好，后面 append 时不用扩容。知道大概要放多少个元素时这样写。
- `d := c[2:5]`：c 的长度只有 2，但切片可以切到容量范围内，所以 `c[2:5]` 合法。d 从底层数组的第 3 个位置开始，到末尾还剩 3 个位置，容量是 3。

## 14. 切片的切片

[Tour 第 14 页](https://go.dev/tour/moretypes/14)

切片的元素可以是任何类型，包括切片，这就是二维切片：

```go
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
```

Tour 原文里每一行写成 `[]string{"_", "_", "_"}`，类型名可以省略（和第 9 节一样），这里写成了 `{"_", "_", "_"}`。

`strings.Join` 就是 Python 的 `" ".join(row)`，只是参数顺序反过来。

## 15. 向切片追加元素

[Tour 第 15 页](https://go.dev/tour/moretypes/15)

`append(s, 元素...)` 在切片末尾追加元素，**返回新的切片**。底层数组放不下时，会分配一个更大的数组，把原来的元素复制过去，返回的切片指向新数组。

```go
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
```

- **必须写 `s = append(s, ...)`**。只写 `append(s, 1)` 编译不过：

  ```
  ./main.go:2:29: append(s, 1) (value of type []int) is not used
  ```

- 容量每次涨多少由运行时决定，和 Go 版本、元素大小、编译器优化都有关，不要依赖具体数字。上面的 `cap=6` 是本机 Go 1.25 实际跑出来的。同样在 Go 1.25 上，在循环里一个一个 append 2000 次，容量依次是：

  ```
  4 8 16 32 64 128 256 512 848 1280 1792 2560
  ```

  小的时候翻倍，大了以后每次涨得少一些。

**容量够不够，决定了 append 会不会改到别人**：

```go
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
```

- 第一次 append：s 的容量是 4，还放得下，99 直接写进了底层数组，**把 base 的 3 覆盖了**。
- 第二次 append：要放 6 个，超过容量 4，换了新数组。之后 `s[0] = -1` 只改新数组，base 不受影响。

**和本仓库 Python 部分的关系**：这个「容量不够就申请一块更大的、把旧的复制过去」，就是动态数组的扩容，和 Python 的 `list.append`、本仓库要手写的 [`ArrayList`](../../../src/data_structures/linear/array_list.py) 是一回事。区别是 Python 的 list 把扩容藏起来了，Go 把容量摆在明面上，还会让共享同一个数组的切片互相影响。

## 16. range

[Tour 第 16 页](https://go.dev/tour/moretypes/16)

`for` 加 `range` 遍历切片或映射。遍历切片时每轮给两个值：**下标**，和那个元素的**副本**。

```go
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
```

v 是副本，在循环里改 v 不会改到切片。要改元素就写 `pow[i] = ...`（下一节的例子就是这样）。

**和 Python 比**：`for i, v := range s` 相当于 Python 的 `for i, v in enumerate(s)`。

## 17. range（续）

[Tour 第 17 页](https://go.dev/tour/moretypes/17)

不需要的值用 `_` 丢掉；只要下标的话，第二个变量可以整个不写：

```go
for i, _ := range pow
for _, value := range pow
for i := range pow
```

```go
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
```

为什么要 `_`：Go 里声明了不用的变量会编译报错（第 1 章），写成 `for i, v := range pow` 却不用 i 就过不了，所以用 `_` 明确表示「不要这个」。

**和 Python 比**：`for _, v := range s` 就是 Python 的 `for v in s`；`for i := range s` 是 `for i in range(len(s))`。

## 18. 练习：切片

[Tour 第 18 页](https://go.dev/tour/moretypes/18)

骨架：[pic.go](pic.go)

```go
func Pic(dx, dy int) [][]uint8
```

**题目**：实现 `Pic`，返回一个长度为 dy 的切片，每个元素是长度为 dx 的 `[]uint8`。把结果当成一张图片，每个整数是一个点的灰度（0 是黑，255 是白）。图案自己定，Tour 建议试试这几个函数：

- `(x+y)/2`
- `x*y`
- `x^y`（Go 里 `^` 是按位异或，不是乘方）

**提示**：

- 先用 `make([][]uint8, dy)` 建外层，再在循环里给每一行 `make([]uint8, dx)`。只建外层的话，每一行都是 nil 切片，往里写会越界：

  ```
  panic: runtime error: index out of range [0] with length 0
  ```
- x、y 是 int，算出来要转成 uint8：`uint8(...)`。超过 255 的部分会被截掉（取低 8 位），图案就是这么来的。
- 想想哪个循环变量是行、哪个是列：`p[y][x]`。

**怎么看结果**：Tour 网页上 `pic.Show(Pic)` 会直接显示图片。本仓库复制了同一个包（[internal/pic](../internal/README.md)），导入路径是 `github.com/cloudsmithy/cs-playground/go/tour/internal/pic`。

- `pic.Show` 会用 256 × 256 调用你的 `Pic`，把图编成 PNG，再转成 base64 打印成一行 `IMAGE:...`。终端里只能看到一长串字符。
- 想看图：在测试里调用 `pic.Show(Pic)`，把那一行去掉 `IMAGE:` 前缀，用 base64 解码存成 `.png` 文件，再用图片查看器打开。命令行的 `grep`、`sed`、`base64 -d` 就能做到；也可以不经过 pic，自己用标准库 `image`、`image/png` 直接写文件。具体怎么写，自己试。

## 19. 映射

[Tour 第 19 页](https://go.dev/tour/moretypes/19)

映射（map）把键映射到值，类型写成 `map[键类型]值类型`。零值是 `nil`：nil 映射没有键，也**不能往里加键**。用 `make` 创建一个可以用的空映射。

```go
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
```

Tour 原文这里的结构体也叫 `Vertex`，但本仓库的示例都在同一个包里，和第 2 节的 `Vertex` 重名，所以改叫 `LatLong`。

忘了 `make`，往 nil 映射里写，运行时 panic：

```
panic: assignment to entry in nil map
```

读 nil 映射倒没事，`m["x"]` 返回零值，`len(m)` 是 0。

**和 Python 比**：就是 Python 的 `dict`。键要能用 `==` 比较（数字、字符串、结构体都行，切片不行），就像 Python 的键要可哈希。

## 20. 映射字面量

[Tour 第 20 页](https://go.dev/tour/moretypes/20)

和结构体字面量差不多，但键必须写：

```go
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
```

- 多行写的时候，最后一项后面也要有逗号。漏了编译报错：

  ```
  ./main.go:6:9: syntax error: unexpected newline in composite literal; possibly missing comma or }
  ```

  Python 允许尾逗号但不强制，Go 是强制的（这样加一行只改一行，diff 干净）。
- 遍历映射的顺序是随机的（故意的，防止你依赖顺序），但 `fmt.Println` 打印映射时会**按键排序**，所以上面的输出是固定的，可以写 `// Output:`。

## 21. 映射字面量（续）

[Tour 第 21 页](https://go.dev/tour/moretypes/21)

值的类型名可以省略：

```go
// 值的类型名可以省略，Go 从映射的类型知道它是 LatLong。
func Example_mapLiteralsContinued() {
	m := map[string]LatLong{
		"Bell Labs": {40.68433, -74.39967},
		"Google":    {37.42202, -122.08408},
	}
	fmt.Println(m)
	// Output: map[Bell Labs:{40.68433 -74.39967} Google:{37.42202 -122.08408}]
}
```

## 22. 修改映射

[Tour 第 22 页](https://go.dev/tour/moretypes/22)

| 操作 | 写法 |
|---|---|
| 插入或修改 | `m[key] = elem` |
| 读取 | `elem = m[key]` |
| 删除 | `delete(m, key)` |
| 判断键在不在 | `elem, ok = m[key]` |

```go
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
```

- 删除以后再读，**不报错，返回零值 0**。
- 所以光看 `m["Answer"]` 是 0，分不清「键不存在」和「键存在、值就是 0」。要区分就用两个返回值的写法：`v, ok := m[key]`，ok 是 false 表示键不存在。这种写法叫 comma ok，后面类型断言、通道也会用到。

**和 Python 比**：

| 操作 | Python dict | Go map |
|---|---|---|
| 读不存在的键 | `d["x"]` 抛 `KeyError: 'x'` | `m["x"]` 返回零值，不报错 |
| 读不到给默认值 | `d.get("x", 0)` | `m["x"]` 本身就是零值 |
| 判断键在不在 | `"x" in d` | `_, ok := m["x"]` |
| 删除 | `del d["x"]`，不存在抛 `KeyError` | `delete(m, "x")`，不存在也不报错 |

Go 的 map 用起来像 Python 的 `collections.defaultdict`：读不存在的键直接给零值。下一道练习数单词就靠这个。

## 23. 练习：映射

[Tour 第 23 页](https://go.dev/tour/moretypes/23)

骨架：[word_count.go](word_count.go)

```go
func WordCount(s string) map[string]int
```

**题目**：实现 `WordCount`，返回字符串 s 里每个「单词」出现的次数。单词按空白分开，标点算单词的一部分：`"dog."` 和 `"dog"` 是两个不同的单词。

**提示**：

- 标准库 [`strings.Fields`](https://pkg.go.dev/strings#Fields) 按空白把字符串切成单词切片，相当于 Python 的 `s.split()`（不带参数）。
- 想想第 22 节：读不存在的键返回 0，所以计数不用先判断键在不在。
- 返回的映射要先 `make`，不然写入会 panic（第 19 节）。

**怎么验证**：Tour 用 `wc.Test(WordCount)` 检查。本仓库复制了同一个包，在测试里导入 `github.com/cloudsmithy/cs-playground/go/tour/internal/wc` 再调用就行。它会用四句话测你的函数，每句打印 PASS 或 FAIL。比如函数一直返回 `map[string]int{"x": 1}` 时，打印的是：

```
FAIL
 f("I am learning Go!") =
  map[string]int{"x":1}
 want:
  map[string]int{"Go!":1, "I":1, "am":1, "learning":1}
```

要注意两点：

- `wc.Test` 遇到第一个 FAIL 就停。
- 它**只打印，不会让 `go test` 失败**：上面 FAIL 了，`go test` 最后照样显示 PASS。所以要加 `-v` 看输出；或者自己用 `testing` 包写断言，比较 `WordCount` 的返回值和你期望的映射。

## 24. 函数值

[Tour 第 24 页](https://go.dev/tour/moretypes/24)

函数也是值：可以赋给变量、当参数传给别的函数、当返回值。

```go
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
```

- `func(float64, float64) float64` 是一个**类型**：「接收两个 float64、返回一个 float64 的函数」。`compute` 的参数就是这个类型。
- `hypot` 是一个匿名函数（没有名字，直接赋给变量），相当于 Python 的 `lambda`，但函数体可以写多行。
- `math.Pow` 是标准库函数，类型正好也是 `func(float64, float64) float64`，所以也能传进去：`math.Pow(3, 4)` = 81。

**和 Python 比**：Python 里函数本来就是对象，`compute(math.pow)` 一样能写。区别是 Go 的参数类型要写清楚函数签名，传错了签名的函数编译不过。

## 25. 函数闭包

[Tour 第 25 页](https://go.dev/tour/moretypes/25)

闭包（closure）是一个引用了外面变量的函数值。它可以读、也可以**改**这些变量，就像变量被「装」进了这个函数里。

```go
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
```

- 每调用一次 `adder()`，就新建一个 `sum` 和一个引用它的闭包。`pos` 和 `neg` 各有各的 sum，互不影响。
- `pos` 依次加上 0、1、2……9，第 n 行是 0 + 1 + … + (n−1)；`neg` 每次加 −2i，正好是 pos 的 −2 倍。
- `adder` 已经返回了，`sum` 还活着：只要还有闭包引用它，Go 就不会回收它。

**和 Python 比**：Python 也有闭包，但**改**外层变量要写 `nonlocal`：

```python
def adder():
    total = 0

    def add(x):
        nonlocal total
        total += x
        return total

    return add
```

忘了 `nonlocal`，Python 会把 `total` 当成内层函数自己的局部变量，调用时报：

```
UnboundLocalError: cannot access local variable 'total' where it is not associated with a value
```

Go 不需要 `nonlocal`：`sum += x` 里的 sum 就是外层那个，因为内层没有用 `:=` 声明新的 sum。反过来，如果在闭包里写 `sum := ...`，就是声明了一个新的局部变量，外层的 sum 不会变，这是 Go 这边要小心的地方。

## 26. 练习：斐波那契闭包

[Tour 第 26 页](https://go.dev/tour/moretypes/26)

骨架：[fibonacci.go](fibonacci.go)

```go
func fibonacci() func() int
```

**题目**：实现 `fibonacci`，它返回一个函数（闭包），每调用一次，就返回斐波那契数列的下一个数：0, 1, 1, 2, 3, 5, …

**提示**：

- 照着第 25 节的 `adder` 写：在 `fibonacci` 里声明变量，返回的闭包读写它们。
- 只要记住**前两个数**就够了。想想每调用一次，这两个数怎么往后挪一格。
- Go 支持同时赋值 `a, b = b, a+b`，和 Python 一样，右边先全部算完再赋值。
- 第一次调用要返回 0，不是 1。先想清楚：是先返回再挪，还是先挪再返回？

**怎么验证**：函数名是小写的 `fibonacci`（和 Tour 一样），包外看不见。测试文件 [fibonacci_test.go](fibonacci_test.go) 写的是 `package moretypes`，和它同一个包，可以直接调用。连续调用 10 次，应该得到 0 1 1 2 3 5 8 13 21 34。

---

## 这一章要记住的

| 规矩 | 违反了 / 忘了会怎样 |
|---|---|
| 指针不能做运算 | `invalid operation: p++ (non-numeric type *int)` |
| nil 指针不能解引用 | `panic: runtime error: invalid memory address or nil pointer dereference` |
| 数组长度是类型的一部分 | `cannot use b (variable of type [3]int) as [2]int value in assignment` |
| 数组赋值会复制，切片不会 | 改了切片，共享同一个底层数组的切片和数组都跟着变 |
| Python 的列表切片是副本，Go 的切片是视图 | 以为改的是副本，结果改了原数组 |
| 切片下标不能越界，扩长度不能超过容量 | `index out of range [5] with length 3`、`slice bounds out of range [:6] with capacity 5` |
| append 要接住返回值 | `append(s, 1) (value of type []int) is not used` |
| append 容量够时会写进原数组 | 覆盖了共享底层数组的其他切片的元素 |
| 二维切片的每一行也要 make | `panic: runtime error: index out of range [0] with length 0` |
| map 要 make 了才能写 | `panic: assignment to entry in nil map` |
| 多行字面量最后一项也要逗号 | `syntax error: unexpected newline in composite literal; possibly missing comma or }` |
| map 读不存在的键返回零值 | 不报错；要区分「不存在」和「值是零」用 `v, ok := m[k]` |
| range 给的值是副本 | 改 v 不影响切片，要改写 `s[i] = ...` |
| 闭包里用 `:=` 会声明新变量 | 外层变量没被改到 |

下一章：[第 4 章 方法和接口](../methods/README.md)。

## 参考

- Go Tour：[More types: structs, slices, and maps](https://go.dev/tour/moretypes/1)；中文版：[更多类型：结构体、切片和映射](https://tour.go-zh.org/moretypes/1)
- Go 官方博客：[Go Slices: usage and internals](https://go.dev/blog/slices-intro)（切片的长度、容量和底层数组）
- Go 官方博客：[Arrays, slices (and strings): The mechanics of 'append'](https://go.dev/blog/slices)（append 是怎么扩容的）
- Go 官方博客：[Go maps in action](https://go.dev/blog/maps)（映射的用法、零值、遍历顺序）
- [Effective Go](https://go.dev/doc/effective_go)：Allocation with new / make、Arrays、Slices、Maps 几节
- Go 语言规范：[The Go Programming Language Specification](https://go.dev/ref/spec)（Pointer types、Slice types、Map types、Function literals）
- 标准库：[strings.Fields](https://pkg.go.dev/strings#Fields)、[encoding/base64](https://pkg.go.dev/encoding/base64)
