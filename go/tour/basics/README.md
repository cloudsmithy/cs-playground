# 第 1 章 基础：包、变量和函数

对应 Go Tour 的 [Packages, variables, and functions](https://go.dev/tour/basics/1)（中文版《Go 语言之旅》：[包、变量与函数](https://tour.go-zh.org/basics/1)）。

这一章学 Go 程序最基本的骨架：代码放在哪个包里、怎么导入别的包、怎么写函数、怎么声明变量和常量、有哪些基本类型。没有练习题。

示例代码都在 [example_test.go](example_test.go)。每个示例末尾的 `// Output:` 注释就是真实输出，`go test` 会逐字核对，对不上就报错。

```bash
cd go
# 跑这一章全部示例，-v 显示每个示例的名字
go test ./tour/basics -v
# 只跑一个示例
go test ./tour/basics -v -run Example_imports
```

> 想自己改着玩：改示例里的代码，同时把 `// Output:` 改成你预期的输出，再跑 `go test`。对了就 PASS，不对它会把实际输出打出来（`got:` 和 `want:`）。

---

## 1. 包

[Tour 第 1 页](https://go.dev/tour/basics/1)

- 每个 Go 文件第一行都是 `package 包名`，同一个目录下的文件属于同一个包。
- 可执行程序从 `main` 包的 `main` 函数开始运行。本仓库的示例放在测试文件里，不用写 `main`。
- 导入的包，用的时候写**导入路径的最后一段**：导入 `"math/rand"`，用的时候写 `rand.Intn`。

```go
func Example_packages() {
	// rand.Intn(10) 每次结果不同，所以这个示例不写 Output，只编译不运行
	fmt.Println("My favorite number is", rand.Intn(10))
}
```

示例没写 `// Output:` 的话，`go test` 只检查它能不能编译，不会运行它。

**和 Python 比**：Python 一个 `.py` 文件就是一个模块；Go 是一个**目录**一个包，目录里所有 `.go` 文件共享同一个包的命名空间，互相之间不用 import。

## 2. 导入

[Tour 第 2 页](https://go.dev/tour/basics/2)

多个导入推荐用括号分组：

```go
import (
	"fmt"
	"math"
)
```

```go
func Example_imports() {
	fmt.Printf("Now you have %g problems.\n", math.Sqrt(7))
	// Output: Now you have 2.6457513110645907 problems.
}
```

导入了不用，编译直接报错，不是警告：

```
./main.go:2:8: "os" imported and not used
```

**和 Python 比**：Python 多余的 import 只是 lint 警告（ruff 的 F401），Go 是编译错误。`gofmt` 和编辑器的「保存时整理 import」会帮你自动加、删。

## 3. 导出名

[Tour 第 3 页](https://go.dev/tour/basics/3)

**首字母大写的名字才能从包外访问**，叫「导出」（exported）。`math.Pi` 能用，`math.pi` 编译不过：

```go
func Example_exportedNames() {
	fmt.Println(math.Pi)
	// Output: 3.141592653589793
}
```

写成 `math.pi` 的报错：

```
./main.go:3:32: undefined: math.pi (but have Pi)
```

**和 Python 比**：Python 用下划线开头 `_name` 表示「内部的，别用」，但只是约定，硬要用还是能用；Go 靠首字母大小写，是编译器强制的。

## 4、5. 函数

[Tour 第 4 页](https://go.dev/tour/basics/4)、[第 5 页](https://go.dev/tour/basics/5)

- 类型写在参数名**后面**：`x int`，不是 `int x`。
- 返回值类型写在参数列表后面。
- 连续几个参数类型相同，可以只在最后一个写类型：`x int, y int` 简写成 `x, y int`。

```go
func add(x, y int) int {
	return x + y
}

func Example_functions() {
	fmt.Println(add(42, 13))
	// Output: 55
}
```

为什么类型写在后面：从左往右读就是「x 是 int」，复杂的类型（比如函数类型）也不会绕。Go 官方博客有一篇 [Go's Declaration Syntax](https://go.dev/blog/declaration-syntax) 专门讲这个。

**和 Python 比**：长得很像 Python 的类型注解 `def add(x: int, y: int) -> int`，只是没有冒号和箭头。区别是 Go 的类型是**必须的**，而且编译时检查，相当于永远开着 mypy strict。

## 6. 多返回值

[Tour 第 6 页](https://go.dev/tour/basics/6)

函数可以返回好几个值，返回值类型用括号括起来：

```go
func swap(x, y string) (string, string) {
	return y, x
}

func Example_multipleResults() {
	a, b := swap("hello", "world")
	fmt.Println(a, b)
	// Output: world hello
}
```

**和 Python 比**：Python 的 `return y, x` 其实返回的是一个元组，Go 是真的返回两个值，没有元组这个东西。后面讲错误处理时会大量用到：`value, err := f()`。

## 7. 命名返回值

[Tour 第 7 页](https://go.dev/tour/basics/7)

返回值可以起名字，它们在函数一开始就是声明好的变量（值是零值）。不带参数的 `return` 把它们当前的值返回，叫「裸返回」（naked return）：

```go
func split(sum int) (x, y int) {
	x = sum * 4 / 9
	y = sum - x
	return
}

func Example_namedResults() {
	fmt.Println(split(17))
	// Output: 7 10
}
```

17 × 4 / 9：整数除法向零截断，68 / 9 = 7；y = 17 − 7 = 10。

裸返回只适合这种很短的函数，函数一长就看不出返回的是什么了。

## 8. 变量

[Tour 第 8 页](https://go.dev/tour/basics/8)

`var` 声明变量，类型写在最后，可以一次声明好几个。`var` 可以写在包级别（函数外面），也可以写在函数里：

```go
var c, python, java bool

func Example_variables() {
	var i int
	fmt.Println(i, c, python, java)
	// Output: 0 false false false
}
```

没给初始值的变量都是「零值」，第 12 节细讲。

## 9. 变量的初始化

[Tour 第 9 页](https://go.dev/tour/basics/9)

声明时可以给初始值，一个变量一个值。**有初始值就可以不写类型**，类型从初始值推出来：

```go
func Example_variablesWithInitializers() {
	var i, j int = 1, 2
	// 有初始值就可以不写类型，类型从初始值推出来
	var c, python, java = true, false, "no!"
	fmt.Println(i, j, c, python, java)
	// Output: 1 2 true false no!
}
```

`c`、`python`、`java` 三个变量类型各不相同（bool、bool、string），一句 `var` 也能声明。

## 10. 短变量声明

[Tour 第 10 页](https://go.dev/tour/basics/10)

函数里可以用 `:=` 代替 `var`，声明加赋值一步完成，类型自动推导。这是 Go 里最常见的写法：

```go
func Example_shortVariableDeclarations() {
	var i, j int = 1, 2
	k := 3
	c, python, java := true, false, "no!"
	fmt.Println(i, j, k, c, python, java)
	// Output: 1 2 3 true false no!
}
```

两条规矩：

1. `:=` **只能在函数里**用。写在函数外面：

   ```
   ./main.go:2:1: syntax error: non-declaration statement outside function body
   ```

2. `:=` 左边**至少要有一个新变量**。对已有的变量再用 `:=`：

   ```
   ./main.go:3:25: no new variables on left side of :=
   ```

   已有的变量改值用 `=`。

还有一条和 import 一样：**声明了不用，编译报错**：

```
./main.go:2:15: declared and not used: x
```

**和 Python 比**：Python 没有「声明」，`x = 1` 第一次赋值就创建变量。Go 区分「声明」（`var`、`:=`）和「赋值」（`=`），写错了编译器会告诉你。

## 11. 基本类型

[Tour 第 11 页](https://go.dev/tour/basics/11)

| 类别 | 类型 |
|---|---|
| 布尔 | `bool` |
| 字符串 | `string` |
| 有符号整数 | `int`、`int8`、`int16`、`int32`、`int64` |
| 无符号整数 | `uint`、`uint8`、`uint16`、`uint32`、`uint64`、`uintptr` |
| 字节 | `byte`（就是 `uint8`） |
| Unicode 码点 | `rune`（就是 `int32`） |
| 浮点 | `float32`、`float64` |
| 复数 | `complex64`、`complex128` |

`int`、`uint` 在 64 位机器上是 64 位。没有特殊理由，整数就用 `int`。

```go
var (
	ToBe   bool       = false
	MaxInt uint64     = 1<<64 - 1
	z      complex128 = cmplx.Sqrt(-5 + 12i)
)

func Example_basicTypes() {
	fmt.Printf("Type: %T Value: %v\n", ToBe, ToBe)
	fmt.Printf("Type: %T Value: %v\n", MaxInt, MaxInt)
	fmt.Printf("Type: %T Value: %v\n", z, z)
	// Output:
	// Type: bool Value: false
	// Type: uint64 Value: 18446744073709551615
	// Type: complex128 Value: (2+3i)
}
```

- `var ( ... )` 和 import 一样可以分组。
- `%T` 打印类型，`%v` 打印值，是 `fmt.Printf` 最常用的两个占位符。

**和 Python 比**：Python 的 `int` 没有大小上限；Go 的整数有固定位数，会溢出。比如 `int64` 最大是 9223372036854775807，再加 1 就变成负数，不会报错，要自己注意。

## 12. 零值

[Tour 第 12 页](https://go.dev/tour/basics/12)

没给初始值的变量是它类型的**零值**：

| 类型 | 零值 |
|---|---|
| 数字 | `0` |
| 布尔 | `false` |
| 字符串 | `""`（空字符串） |

```go
func Example_zeroValues() {
	var i int
	var f float64
	var b bool
	var s string
	fmt.Printf("%v %v %v %q\n", i, f, b, s)
	// Output: 0 0 false ""
}
```

`%q` 会给字符串加上引号，所以空字符串能看出来是 `""`；用 `%v` 就什么都看不见。（和 Python 的 `!r` 一个作用。）

**和 Python 比**：Python 用一个没赋值的变量会抛 `NameError`；Go 的变量声明了就一定有值，不存在「未初始化」的状态。后面章节的指针、切片、映射的零值是 `nil`，到时候再讲。

## 13. 类型转换

[Tour 第 13 页](https://go.dev/tour/basics/13)

`T(v)` 把值 v 转成类型 T。**Go 不会自动转换类型**，int 和 float64 不能直接算：

```go
func Example_typeConversions() {
	var x, y int = 3, 4
	var f float64 = math.Sqrt(float64(x*x + y*y))
	var z uint = uint(f)
	fmt.Println(x, y, z)
	// Output: 3 4 5
}
```

`math.Sqrt` 只接受 float64，所以要先 `float64(...)`。int 和 float64 直接相加：

```
./main.go:3:63: invalid operation: i + f (mismatched types int and float64)
```

**和 Python 比**：Python 里 `1 + 2.5` 自动变成 `3.5`；Go 要写成 `float64(i) + f`。麻烦一点，但不会出现「不知道什么时候变成了 float」的情况。

## 14. 类型推导

[Tour 第 14 页](https://go.dev/tour/basics/14)

用 `:=` 或不带类型的 `var` 时，变量的类型从右边的值推出来：

- 右边是有类型的变量，新变量就是同一个类型。
- 右边是不带类型的数字常量，按写法决定：整数是 `int`，带小数点是 `float64`，带 `i` 是 `complex128`。

```go
func Example_typeInference() {
	v := 42
	fmt.Printf("v is of type %T\n", v)
	w := 3.142
	fmt.Printf("w is of type %T\n", w)
	// Output:
	// v is of type int
	// w is of type float64
}
```

## 15. 常量

[Tour 第 15 页](https://go.dev/tour/basics/15)

用 `const` 声明，可以是字符、字符串、布尔或数值。**常量不能用 `:=` 声明。**

```go
const Pi = 3.14

func Example_constants() {
	const World = "世界"
	fmt.Println("Hello", World)
	fmt.Println("Happy", Pi, "Day")

	const Truth = true
	fmt.Println("Go rules?", Truth)
	// Output:
	// Hello 世界
	// Happy 3.14 Day
	// Go rules? true
}
```

Go 的源代码是 UTF-8，字符串里直接写中文没问题。

**和 Python 比**：Python 的「常量」只是约定用大写名字，照样能改；Go 的 `const` 改了编译报错。

## 16. 数值常量

[Tour 第 16 页](https://go.dev/tour/basics/16)

数值常量是**高精度的值**，本身没有固定类型（叫 untyped constant），用在哪里，就按那里需要的类型来算：

```go
const (
	// 1 左移 100 位，int 根本放不下，但常量可以
	Big = 1 << 100
	// 再右移 99 位，就是 2
	Small = Big >> 99
)

func needInt(x int) int { return x*10 + 1 }

func needFloat(x float64) float64 {
	return x * 0.1
}

func Example_numericConstants() {
	fmt.Println(needInt(Small))
	fmt.Println(needFloat(Small))
	fmt.Println(needFloat(Big))
	// Output:
	// 21
	// 0.2
	// 1.2676506002282295e+29
}
```

- `Small` 是 2，传给 `needInt` 当 int 用，传给 `needFloat` 当 float64 用，都可以。
- `Big` 是 2¹⁰⁰，当 float64 用没问题；但当 int 用就溢出了。比如 `fmt.Println(Big)`，Println 要把它当 int：

  ```
  ./main.go:4:27: cannot use Big (untyped int constant 1267650600228229401496703205376) as int value in argument to fmt.Println (overflows)
  ```

  注意这是**编译时**就报的错，常量溢出不会等到运行时。

---

## 这一章要记住的

| 规矩 | 违反了会怎样 |
|---|---|
| 首字母大写才导出 | `undefined: math.pi (but have Pi)` |
| 导入了必须用 | `"os" imported and not used` |
| 声明了必须用 | `declared and not used: x` |
| `:=` 只能在函数里，左边至少一个新变量 | `non-declaration statement outside function body`、`no new variables on left side of :=` |
| 类型不会自动转换 | `mismatched types int and float64` |
| 没赋值的变量是零值 | 不会报错，但要知道它是 0 / false / "" |

下一章：[第 2 章 流程控制](../flowcontrol/README.md)。

## 参考

- Go Tour：[Packages, variables, and functions](https://go.dev/tour/basics/1)；中文版：[包、变量与函数](https://tour.go-zh.org/basics/1)
- Go 语言规范：[Declarations and scope](https://go.dev/ref/spec#Declarations_and_scope)、[Constants](https://go.dev/ref/spec#Constants)
- Go 官方博客：[Go's Declaration Syntax](https://go.dev/blog/declaration-syntax)、[Constants](https://go.dev/blog/constants)
- `go test` 的示例函数：[Testable Examples in Go](https://go.dev/blog/examples)
