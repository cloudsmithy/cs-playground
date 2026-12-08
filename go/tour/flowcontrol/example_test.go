package flowcontrol_test

import (
	"fmt"
	"math"
	"runtime"
	"time"
)

// ---------- 1. for ----------

// Go 只有 for 一种循环：初始化语句; 条件表达式; 后置语句，三段都不用括号。
func Example_for() {
	sum := 0
	for i := 0; i < 10; i++ {
		sum += i
	}
	fmt.Println(sum)
	// Output: 45
}

// ---------- 2. for（续） ----------

// 初始化语句和后置语句都可以省略，分号还留着。
// Tour 原文写的是 for ; sum < 1000; { ... }，两段都省略，
// gofmt 会把它改成第 3 节的 for sum < 1000 { ... }，所以这里各省一段来演示。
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

// ---------- 3. for 就是 Go 的 while ----------

// 只剩条件的话，分号也可以去掉，就是别的语言里的 while。
func Example_forIsWhile() {
	sum := 1
	for sum < 1000 {
		sum += sum
	}
	fmt.Println(sum)
	// Output: 1024
}

// ---------- 4. 无限循环 ----------

// 条件也省略，就是死循环。这个示例没写 Output，只编译不运行，否则 go test 会卡住。
func Example_forever() {
	for {
	}
}

// ---------- 5. if ----------

// 条件不用括号，大括号必须有。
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

// ---------- 6. if 的简短语句 ----------

// if 后面可以先写一句简短语句，里面声明的 v 只在这个 if 里有效。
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

// ---------- 7. if 和 else ----------

// 简短语句里声明的 v，在 else 里也能用；出了整个 if-else 就不能用了。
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

// ---------- 9. switch ----------

// 运行在哪个系统上，输出就不一样，所以这个示例没写 Output，只编译不运行。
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

// 同样的 switch，换成写死的值，输出就固定了。
// 每个 case 执行完自动结束，不会往下掉进下一个 case，不用写 break。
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

// ---------- 10. switch 的求值顺序 ----------

// 今天是星期几每天都不一样，所以这个示例没写 Output，只编译不运行。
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

// 把「今天」写死成星期四：case 从上往下一个个比，today + 2 是星期六，匹配上就停。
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

// case 只在走到它的时候才求值，匹配上以后，后面的 case 根本不会算。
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

// ---------- 11. 没有条件的 switch ----------

// 现在几点每次都不一样，所以这个示例没写 Output，只编译不运行。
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

// 把钟点写死：switch 后面什么都不写，等于 switch true，用来代替一长串 if-else。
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

// ---------- 12. defer ----------

// defer 的函数调用推迟到外层函数返回时才执行。
func Example_defer() {
	defer fmt.Println("world")

	fmt.Println("hello")
	// Output:
	// hello
	// world
}

// defer 的参数是当场求值的，只有调用本身被推迟。
func Example_deferArgsEvaluatedNow() {
	x := 1
	defer fmt.Println("defer 时 x 是", x)
	x = 2
	fmt.Println("返回前 x 是", x)
	// Output:
	// 返回前 x 是 2
	// defer 时 x 是 1
}

// ---------- 13. defer 栈 ----------

// 多个 defer 按后进先出的顺序执行，像一个栈。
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
