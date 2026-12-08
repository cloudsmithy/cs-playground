package basics_test

import (
	"fmt"
	"math"
	"math/cmplx"
	"math/rand"
)

// ---------- 1. 包 ----------

// 包名是导入路径的最后一段：math/rand 用的时候写 rand。
func Example_packages() {
	// rand.Intn(10) 每次结果不同，所以这个示例不写 Output，只编译不运行
	fmt.Println("My favorite number is", rand.Intn(10))
}

// ---------- 2. 导入 ----------

// 多个包用括号分组导入，见文件开头的 import。
func Example_imports() {
	fmt.Printf("Now you have %g problems.\n", math.Sqrt(7))
	// Output: Now you have 2.6457513110645907 problems.
}

// ---------- 3. 导出名 ----------

// 首字母大写的名字才能从包外访问：math.Pi 可以，math.pi 编译不过。
func Example_exportedNames() {
	fmt.Println(math.Pi)
	// Output: 3.141592653589793
}

// ---------- 4、5. 函数 ----------

// 类型写在参数名后面；连续几个参数类型相同，可以只在最后写一次。
func add(x, y int) int {
	return x + y
}

func Example_functions() {
	fmt.Println(add(42, 13))
	// Output: 55
}

// ---------- 6. 多返回值 ----------

func swap(x, y string) (string, string) {
	return y, x
}

func Example_multipleResults() {
	a, b := swap("hello", "world")
	fmt.Println(a, b)
	// Output: world hello
}

// ---------- 7. 命名返回值 ----------

// x、y 是命名返回值，一进函数就是零值；不带值的 return 把它们原样返回。
func split(sum int) (x, y int) {
	x = sum * 4 / 9
	y = sum - x
	return
}

func Example_namedResults() {
	fmt.Println(split(17))
	// Output: 7 10
}

// ---------- 8. 变量 ----------

// var 可以写在包级别，也可以写在函数里。
var c, python, java bool

func Example_variables() {
	var i int
	fmt.Println(i, c, python, java)
	// Output: 0 false false false
}

// ---------- 9. 变量的初始化 ----------

func Example_variablesWithInitializers() {
	var i, j int = 1, 2
	// 有初始值就可以不写类型，类型从初始值推出来
	var c, python, java = true, false, "no!"
	fmt.Println(i, j, c, python, java)
	// Output: 1 2 true false no!
}

// ---------- 10. 短变量声明 ----------

// := 只能在函数里用，函数外面必须用 var。
func Example_shortVariableDeclarations() {
	var i, j int = 1, 2
	k := 3
	c, python, java := true, false, "no!"
	fmt.Println(i, j, k, c, python, java)
	// Output: 1 2 3 true false no!
}

// ---------- 11. 基本类型 ----------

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

// ---------- 12. 零值 ----------

// 没给初始值的变量是零值：数字 0，布尔 false，字符串 ""。
func Example_zeroValues() {
	var i int
	var f float64
	var b bool
	var s string
	fmt.Printf("%v %v %v %q\n", i, f, b, s)
	// Output: 0 0 false ""
}

// ---------- 13. 类型转换 ----------

// 不同类型之间不会自动转换，要写 T(v)。
func Example_typeConversions() {
	var x, y int = 3, 4
	var f float64 = math.Sqrt(float64(x*x + y*y))
	var z uint = uint(f)
	fmt.Println(x, y, z)
	// Output: 3 4 5
}

// ---------- 14. 类型推导 ----------

func Example_typeInference() {
	v := 42
	fmt.Printf("v is of type %T\n", v)
	w := 3.142
	fmt.Printf("w is of type %T\n", w)
	// Output:
	// v is of type int
	// w is of type float64
}

// ---------- 15. 常量 ----------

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

// ---------- 16. 数值常量 ----------

// 数值常量是高精度的值，用在哪里就按那里需要的类型来算。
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
