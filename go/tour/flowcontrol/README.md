# 第 2 章 流程控制：for、if、else、switch 和 defer

对应 Go Tour 的 [Flow control statements: for, if, else, switch and defer](https://go.dev/tour/flowcontrol/1)（中文版《Go 语言之旅》：[流程控制语句](https://tour.go-zh.org/flowcontrol/1)）。

这一章学怎么控制代码的执行顺序：唯一的循环 `for`、条件判断 `if` / `else`、多分支 `switch`，还有 Go 特有的 `defer`。有一道练习：用循环实现平方根函数。

示例代码都在 [example_test.go](example_test.go)，练习的骨架在 [sqrt.go](sqrt.go)。

```bash
cd go
# 跑这一章全部示例
go test ./tour/flowcontrol -v
# 只跑一个示例
go test ./tour/flowcontrol -v -run Example_defer
```

> 有几个示例的输出每次都不一样（看操作系统、看日期、看钟点），或者根本停不下来（死循环），这些示例没写 `// Output:`，`go test` 只检查它们能编译，不会运行。每个这样的示例后面都配了一个把值写死的版本，输出是固定的。

---

## 1. for

[Tour 第 1 页](https://go.dev/tour/flowcontrol/1)

Go **只有 `for` 一种循环**，没有 `while`、`do-while`。基本形式由分号隔开的三段组成：

| 部分 | 什么时候执行 | 例子 |
|---|---|---|
| 初始化语句 | 第一次循环之前，执行一次 | `i := 0` |
| 条件表达式 | 每次循环之前求值，false 就结束 | `i < 10` |
| 后置语句 | 每次循环之后 | `i++` |

```go
func Example_for() {
	sum := 0
	for i := 0; i < 10; i++ {
		sum += i
	}
	fmt.Println(sum)
	// Output: 45
}
```

- 三段**外面没有括号**，循环体的**大括号必须有**。
- 初始化语句里声明的 `i` 只在这个 `for` 里有效。

照着 C 或 Java 的习惯加了括号：

```
./main.go:4:9: syntax error: unexpected :=, expected )
```

**和 Python 比**：Python 写 `for i in range(10):`，Go 写 `for i := 0; i < 10; i++`。Go 也有类似 `for ... in` 的 `for ... range`，第 3 章讲切片时再学。

## 2. for（续）

[Tour 第 2 页](https://go.dev/tour/flowcontrol/2)

初始化语句和后置语句都**可以省略**，分号还留着：

```go
func Example_forContinued() {
	// 省略初始化语句：i 在循环外面声明
	i := 0
	for ; i < 3; i++ {
		fmt.Println("i =", i)
	}

	// 省略后置语句：在循环体里自己改 sum
	for sum := 1; sum < 1000; {
		sum += sum
		if sum >= 1000 {
			fmt.Println("sum =", sum)
		}
	}
	// Output:
	// i = 0
	// i = 1
	// i = 2
	// sum = 1024
}
```

Tour 原文的例子是两段都省略：`for ; sum < 1000; { ... }`。这么写能编译，但 `gofmt` 会自动把它改成下一节的 `for sum < 1000 { ... }`，所以本仓库的示例改成各省一段来演示。

## 3. for 就是 Go 的 while

[Tour 第 3 页](https://go.dev/tour/flowcontrol/3)

只剩条件的话，分号也去掉，这就是别的语言里的 `while`：

```go
func Example_forIsWhile() {
	sum := 1
	for sum < 1000 {
		sum += sum
	}
	fmt.Println(sum)
	// Output: 1024
}
```

sum 每次翻倍：1、2、4……512、1024，到 1024 时条件 `sum < 1000` 不成立，循环结束。

Go 没有 `while` 关键字，写了会被当成一个普通的名字，报语法错误：

```
./main.go:4:8: syntax error: unexpected name sum at end of statement
```

**和 Python 比**：Python 的 `while sum < 1000:` 在 Go 里就是 `for sum < 1000 {`。

## 4. 无限循环

[Tour 第 4 页](https://go.dev/tour/flowcontrol/4)

条件也省略，就是死循环：

```go
func Example_forever() {
	for {
	}
}
```

这个示例**没写 `// Output:`**：真运行的话会一直转下去，`go test` 就卡住了。实际用的时候，循环体里会有 `break` 或 `return` 来跳出。

**和 Python 比**：相当于 `while True:`。

## 5. if

[Tour 第 5 页](https://go.dev/tour/flowcontrol/5)

和 `for` 一样：条件**外面不用括号**，大括号**必须有**：

```go
func sqrt(x float64) string {
	if x < 0 {
		return sqrt(-x) + "i"
	}
	return fmt.Sprint(math.Sqrt(x))
}

func Example_if() {
	fmt.Println(sqrt(2), sqrt(-4))
	// Output: 1.4142135623730951 2i
}
```

负数先取相反数求平方根，再拼上 `"i"` 表示虚数。`fmt.Sprint` 把数字变成字符串，相当于 Python 的 `str()`。

两种常见错误：

- 省掉大括号，写成一行 `if x > 0 fmt.Println(x)`：

  ```
  ./main.go:5:11: syntax error: unexpected name fmt, expected {
  ```

- 条件不是布尔值，比如 `if n {`（n 是 int）：

  ```
  ./main.go:5:5: non-boolean condition in if statement
  ```

**和 Python 比**：Python 里 `if n:`、`if items:` 是常见写法，0、空列表都算假；Go 的条件**必须是 bool**，要写成 `if n != 0`、`if len(items) > 0`。

## 6. if 的简短语句

[Tour 第 6 页](https://go.dev/tour/flowcontrol/6)

`if` 后面可以先写一句简短语句，用分号和条件隔开。这里声明的变量**只在这个 `if` 里有效**：

```go
func pow(x, n, lim float64) float64 {
	if v := math.Pow(x, n); v < lim {
		return v
	}
	return lim
}

func Example_ifWithShortStatement() {
	fmt.Println(
		pow(3, 2, 10),
		pow(3, 3, 20),
	)
	// Output: 9 20
}
```

- `pow(3, 2, 10)`：3² = 9，小于 10，返回 9。
- `pow(3, 3, 20)`：3³ = 27，不小于 20，返回上限 20。

在 `if` 外面用 `v`：

```
./main.go:7:14: undefined: v
```

这种写法在 Go 里非常常见，后面处理错误时天天见：`if err := f(); err != nil { ... }`。

**和 Python 比**：有点像 Python 3.8 的海象运算符 `if (v := x ** n) < lim:`，区别是 Python 的 `v` 出了 if 还能用，Go 的不能。

## 7. if 和 else

[Tour 第 7 页](https://go.dev/tour/flowcontrol/7)

简短语句里声明的变量，在 `else` 里**也能用**：

```go
func powElse(x, n, lim float64) float64 {
	if v := math.Pow(x, n); v < lim {
		return v
	} else {
		fmt.Printf("%g >= %g\n", v, lim)
	}
	// 这里已经不能用 v 了
	return lim
}

func Example_ifAndElse() {
	fmt.Println(
		powElse(3, 2, 10),
		powElse(3, 3, 20),
	)
	// Output:
	// 27 >= 20
	// 9 20
}
```

注意输出的顺序：`27 >= 20` 在 `9 20` **前面**。因为 `fmt.Println` 要先把两个参数都算出来才能打印，算第二个参数 `powElse(3, 3, 20)` 时，里面的 `Printf` 已经先打印了一行。

`else` 必须和前面的 `}` 写在同一行。把 `else` 换到下一行：

```
./main.go:8:2: syntax error: unexpected keyword else, expected }
```

原因是 Go 会在行尾自动补分号，`}` 后面换行就等于语句结束了，`else` 就成了孤零零的一行。

**和 Python 比**：Python 写 `elif`，Go 写 `else if`。

## 8. 练习：循环与函数

[Tour 第 8 页](https://go.dev/tour/flowcontrol/8)

**题目**：自己实现平方根函数。给定 x，找一个 z，让 z² 尽量接近 x。

计算机求平方根通常用一个循环：先猜一个 z，看 z² 离 x 有多远，按下面的公式修正，得到一个更好的猜测：

```go
z -= (z*z - x) / (2*z)
```

反复修正，z 会越来越接近真正的平方根。这个方法叫[牛顿法](https://zh.wikipedia.org/wiki/牛顿法)：`z*z - x` 是 z² 离目标差多少，除以 `2*z`（z² 的导数）是按 z² 变化的快慢来决定这一步修正多少。

**骨架**：[sqrt.go](sqrt.go) 里的 `func Sqrt(x float64) float64`，函数体现在是 `panic("TODO: 自己实现")`，换成你的实现。

**分两步做**：

1. **先固定循环 10 次**，每次把 z 打印出来。初始值用 1。试试 x = 1、2、3……，看看几次就接近答案了。
2. **再改循环条件**：值不再变化（或者变化非常小）时就停下。看看比 10 次多还是少。再试试别的初始值，比如 x 或 x/2。最后和标准库的 [`math.Sqrt`](https://pkg.go.dev/math#Sqrt) 比，差多少？

**提示**：

- 声明浮点数变量，要么写成浮点数的样子，要么做类型转换：

  ```go
  z := 1.0
  z := float64(1)
  ```

  写成 `z := 1` 的话 z 是 int，后面和 float64 一起算会报 `mismatched types`（第 1 章第 13 节）。

- 「变化非常小」怎么判断：记住上一次的 z，算新旧两个值的差的绝对值（`math.Abs`），小于一个很小的数（比如 `1e-10`）就停。
- 打印每一步的 z：在 `Sqrt` 里临时加一行 `fmt.Println(z)`，然后用 `go test -v` 跑你的测试就能看到，调好了再删掉。

**怎么验证**：在 [sqrt_test.go](sqrt_test.go) 里自己写测试。

- 测试函数名以 `Test` 开头，参数是 `t *testing.T`，结果不对就调用 `t.Errorf` 报错。用法见 [testing 包的文档](https://pkg.go.dev/testing)。
- 拿几个 x（比如 1、2、3、100、0.25）算 `Sqrt(x)`，和 `math.Sqrt(x)` 比，差的绝对值小于一个很小的数就算对。浮点数不要用 `==` 比。
- 想一想：`Sqrt(0)` 会怎样？第一步修正时 z 是 1，不会出问题；但如果你把初始值改成 x，第一步就是除以 0。负数呢？Tour 这里不要求处理，第 4 章的练习会回来让你给负数返回错误。

```bash
cd go
go test ./tour/flowcontrol -v -run TestSqrt
```

## 9. switch

[Tour 第 9 页](https://go.dev/tour/flowcontrol/9)

`switch` 是一串 `if - else` 的简写：从上往下找第一个值相等的 `case`，执行它。

```go
func Example_switch() {
	fmt.Print("Go runs on ")
	switch os := runtime.GOOS; os {
	case "darwin":
		fmt.Println("macOS.")
	case "linux":
		fmt.Println("Linux.")
	default:
		// freebsd, openbsd, plan9, windows...
		fmt.Printf("%s.\n", os)
	}
}
```

这个示例**没写 `// Output:`**：`runtime.GOOS` 是当前操作系统，在 Mac 上打印 `macOS.`，在 Linux 上打印 `Linux.`，结果不固定。下面换成写死的值：

```go
func Example_switchFixed() {
	for _, os := range []string{"darwin", "linux", "windows"} {
		switch os {
		case "darwin":
			fmt.Println("macOS.")
		case "linux":
			fmt.Println("Linux.")
		default:
			fmt.Printf("%s.\n", os)
		}
	}
	// Output:
	// macOS.
	// Linux.
	// windows.
}
```

（`for _, os := range []string{...}` 是遍历一组字符串，第 3 章会讲。）

和 C、Java 的 switch 不一样的地方：

- **每个 case 执行完自动结束**，不会继续执行下一个 case，不用写 `break`。真想往下走，要明确写 `fallthrough`。
- case 的值**不一定是常量**，也不一定是整数，字符串、表达式都行。
- `switch` 和 `if` 一样，可以先写一句简短语句（上面的 `os := runtime.GOOS;`）。

**和 Python 比**：Python 3.10 的 `match` / `case` 也不会往下掉；更早的 Python 只能写一串 `if` / `elif`。

## 10. switch 的求值顺序

[Tour 第 10 页](https://go.dev/tour/flowcontrol/10)

case **从上往下**一个个求值，**匹配上就停**，后面的 case 根本不会算：

```go
func Example_switchEvaluationOrder() {
	fmt.Println("When's Saturday?")
	today := time.Now().Weekday()
	switch time.Saturday {
	case today + 0:
		fmt.Println("Today.")
	case today + 1:
		fmt.Println("Tomorrow.")
	case today + 2:
		fmt.Println("In two days.")
	default:
		fmt.Println("Too far away.")
	}
}
```

这个示例**没写 `// Output:`**：今天是星期几，每天跑结果都不同。把「今天」写死成星期四：

```go
func Example_switchEvaluationOrderFixed() {
	today := time.Thursday
	switch time.Saturday {
	case today + 0:
		fmt.Println("Today.")
	case today + 1:
		fmt.Println("Tomorrow.")
	case today + 2:
		fmt.Println("In two days.")
	default:
		fmt.Println("Too far away.")
	}
	// Output: In two days.
}
```

星期四 + 2 是星期六，第三个 case 匹配上。

「匹配上就停」可以直接看出来：让每个 case 求值时都打印一句：

```go
func Example_switchStopsAtFirstMatch() {
	check := func(name string, ok bool) bool {
		fmt.Println("求值", name)
		return ok
	}
	switch true {
	case check("第一个", false):
		fmt.Println("走了第一个")
	case check("第二个", true):
		fmt.Println("走了第二个")
	case check("第三个", true):
		fmt.Println("走了第三个")
	}
	// Output:
	// 求值 第一个
	// 求值 第二个
	// 走了第二个
}
```

第三个 case 的条件也是 true，但根本没被求值。（`check := func(...) ...` 是把一个函数存进变量，第 3 章讲。）

## 11. 没有条件的 switch

[Tour 第 11 页](https://go.dev/tour/flowcontrol/11)

`switch` 后面什么都不写，等于 `switch true`：哪个 case 的条件是 true 就走哪个。用来代替一长串 `if - else if`，读起来更整齐：

```go
func Example_switchWithNoCondition() {
	t := time.Now()
	switch {
	case t.Hour() < 12:
		fmt.Println("Good morning!")
	case t.Hour() < 17:
		fmt.Println("Good afternoon.")
	default:
		fmt.Println("Good evening.")
	}
}
```

这个示例**没写 `// Output:`**：现在几点，每次跑都不一样。把钟点写死：

```go
func Example_switchWithNoConditionFixed() {
	for _, hour := range []int{9, 15, 20} {
		switch {
		case hour < 12:
			fmt.Println(hour, "Good morning!")
		case hour < 17:
			fmt.Println(hour, "Good afternoon.")
		default:
			fmt.Println(hour, "Good evening.")
		}
	}
	// Output:
	// 9 Good morning!
	// 15 Good afternoon.
	// 20 Good evening.
}
```

9 点：第一个 case 就成立。15 点：第一个不成立，第二个成立。20 点：都不成立，走 `default`。

## 12. defer

[Tour 第 12 页](https://go.dev/tour/flowcontrol/12)

`defer` 把一个函数调用**推迟到外层函数返回时**才执行：

```go
func Example_defer() {
	defer fmt.Println("world")

	fmt.Println("hello")
	// Output:
	// hello
	// world
}
```

要注意：**参数是当场求值的**，被推迟的只是调用本身：

```go
func Example_deferArgsEvaluatedNow() {
	x := 1
	defer fmt.Println("defer 时 x 是", x)
	x = 2
	fmt.Println("返回前 x 是", x)
	// Output:
	// 返回前 x 是 2
	// defer 时 x 是 1
}
```

`defer` 那一行执行时 x 是 1，这个 1 就被记下来了，后面 x 改成 2 也不影响。

`defer` 最常见的用途是**收尾**：打开文件后马上 `defer f.Close()`，不管函数从哪个 `return` 出去、甚至中途出错，文件都会被关上。

**和 Python 比**：作用类似 `try: ... finally:` 或者 `with open(...) as f:`，都是保证收尾的代码一定执行。

## 13. defer 栈

[Tour 第 13 页](https://go.dev/tour/flowcontrol/13)

多个 `defer` 会压进一个栈，函数返回时按**后进先出**的顺序执行：

```go
func Example_stackingDefers() {
	fmt.Println("counting")

	for i := 0; i < 10; i++ {
		defer fmt.Println(i)
	}

	fmt.Println("done")
	// Output:
	// counting
	// done
	// 9
	// 8
	// 7
	// 6
	// 5
	// 4
	// 3
	// 2
	// 1
	// 0
}
```

循环里依次 defer 了 0 到 9，返回时先执行最后压进去的 9。这就是本仓库 Python 部分写过的栈 `Stack`：后 push 的先 pop。

想深入了解 defer、panic、recover，看 Go 官方博客的 [Defer, Panic, and Recover](https://go.dev/blog/defer-panic-and-recover)。

---

## 这一章要记住的

| 规矩 | 违反了会怎样 |
|---|---|
| 只有 `for`，没有 `while`；`for 条件 {}` 就是 while，`for {}` 是死循环 | 写 `while`：`unexpected name sum at end of statement` |
| `for`、`if`、`switch` 的条件外面不加括号，大括号必须有 | 加括号：`unexpected :=, expected )`；省大括号：`unexpected name fmt, expected {` |
| `if` 的条件必须是 bool，不像 Python 那样 0 和空值算假 | `non-boolean condition in if statement` |
| `if v := ...; 条件` 里的 v 只在 if / else 里有效 | 出了 if 用 v：`undefined: v` |
| `else` 和前面的 `}` 写在同一行 | `unexpected keyword else, expected }` |
| switch 的 case 执行完自动结束，不用写 break；从上往下求值，匹配上就停 | 不会报错，但要知道它不会往下掉 |
| defer 在函数返回时执行，参数当场求值；多个 defer 后进先出 | 不会报错，但顺序和值容易想错 |

下一章：[第 3 章 更多类型](../moretypes/README.md)。

## 参考

- Go Tour：[Flow control statements](https://go.dev/tour/flowcontrol/1)；中文版：[流程控制语句](https://tour.go-zh.org/flowcontrol/1)
- Go 语言规范：[For statements](https://go.dev/ref/spec#For_statements)、[If statements](https://go.dev/ref/spec#If_statements)、[Switch statements](https://go.dev/ref/spec#Switch_statements)、[Defer statements](https://go.dev/ref/spec#Defer_statements)、[Semicolons](https://go.dev/ref/spec#Semicolons)（行尾自动补分号的规则）
- Go 官方博客：[Defer, Panic, and Recover](https://go.dev/blog/defer-panic-and-recover)
- 标准库：[math.Sqrt](https://pkg.go.dev/math#Sqrt)、[testing](https://pkg.go.dev/testing)
- 维基百科：[牛顿法](https://zh.wikipedia.org/wiki/牛顿法)
