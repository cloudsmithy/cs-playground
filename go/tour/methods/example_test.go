package methods_test

import (
	"fmt"
	"image"
	"io"
	"math"
	"strings"
	"time"
)

// Tour 的好几页都定义了 Vertex、MyFloat、I、T，放进同一个包会重名，
// 所以这里按用途改了名：
//   - Vertex：值接收者的 Abs、指针接收者的 Scale（第 1、4、6、7 页）
//   - VertexP：Abs 和 Scale 都是指针接收者（第 8、9 页）
//   - T：值接收者的 M（第 10 页）；TP：指针接收者的 M（第 11、12 页）

// ---------- 1. 方法 ----------

// Vertex 是平面上的一个点。
type Vertex struct {
	X, Y float64
}

// Abs 是值接收者的方法：v 是调用者的一份副本。
func (v Vertex) Abs() float64 {
	return math.Sqrt(v.X*v.X + v.Y*v.Y)
}

func Example_methods() {
	v := Vertex{3, 4}
	fmt.Println(v.Abs())
	// Output: 5
}

// ---------- 2. 方法就是函数 ----------

// AbsFunc 和 Vertex.Abs 做的事一样，只是把接收者写成了普通参数。
func AbsFunc(v Vertex) float64 {
	return math.Sqrt(v.X*v.X + v.Y*v.Y)
}

func Example_methodsAreFunctions() {
	v := Vertex{3, 4}
	fmt.Println(AbsFunc(v))
	// Output: 5
}

// ---------- 3. 方法（续）：给非结构体类型加方法 ----------

// MyFloat 是自定义的浮点类型，只有在同一个包里定义的类型才能加方法。
type MyFloat float64

func (f MyFloat) Abs() float64 {
	if f < 0 {
		return float64(-f)
	}
	return float64(f)
}

func Example_methodsContinued() {
	f := MyFloat(-math.Sqrt2)
	fmt.Println(f.Abs())
	// Output: 1.4142135623730951
}

// ---------- 4. 指针接收者 ----------

// Scale 是指针接收者的方法：改的是调用者本身。
func (v *Vertex) Scale(f float64) {
	v.X = v.X * f
	v.Y = v.Y * f
}

// ScaleCopy 是值接收者的方法：改的只是副本，调用者不变。
// Tour 第 4 页让你「把 * 去掉试试」，这里写成一个单独的方法对比。
func (v Vertex) ScaleCopy(f float64) {
	v.X = v.X * f
	v.Y = v.Y * f
}

func Example_pointerReceivers() {
	v := Vertex{3, 4}
	v.Scale(10)
	fmt.Println(v.Abs())

	w := Vertex{3, 4}
	w.ScaleCopy(10)
	fmt.Println(w.Abs())
	// Output:
	// 50
	// 5
}

// ---------- 5. 指针和函数 ----------

// ScaleFunc 是 Scale 的函数写法，参数必须是指针才能改到调用者。
func ScaleFunc(v *Vertex, f float64) {
	v.X = v.X * f
	v.Y = v.Y * f
}

func Example_pointersAndFunctions() {
	v := Vertex{3, 4}
	ScaleFunc(&v, 10)
	fmt.Println(AbsFunc(v))
	// Output: 50
}

// ---------- 6. 方法和指针重定向 ----------

// 指针接收者的方法，用值调用也行：v.Scale(2) 会自动变成 (&v).Scale(2)。
// 函数没有这种待遇：ScaleFunc 的参数必须是指针。
func Example_indirection() {
	v := Vertex{3, 4}
	v.Scale(2)
	ScaleFunc(&v, 10)

	p := &Vertex{4, 3}
	p.Scale(3)
	ScaleFunc(p, 8)

	fmt.Println(v, p)
	// Output: {60 80} &{96 72}
}

// ---------- 7. 方法和指针重定向（续） ----------

// 反过来也一样：值接收者的方法，用指针调用也行：p.Abs() 会自动变成 (*p).Abs()。
func Example_indirectionValues() {
	v := Vertex{3, 4}
	fmt.Println(v.Abs())
	fmt.Println(AbsFunc(v))

	p := &Vertex{4, 3}
	fmt.Println(p.Abs())
	fmt.Println(AbsFunc(*p))
	// Output:
	// 5
	// 5
	// 5
	// 5
}

// ---------- 8. 选值接收者还是指针接收者 ----------

// VertexP 的方法都用指针接收者：一个类型的方法最好统一，不要混着用。
type VertexP struct {
	X, Y float64
}

func (v *VertexP) Scale(f float64) {
	v.X = v.X * f
	v.Y = v.Y * f
}

func (v *VertexP) Abs() float64 {
	return math.Sqrt(v.X*v.X + v.Y*v.Y)
}

func Example_choosingReceiver() {
	v := &VertexP{3, 4}
	fmt.Printf("Before scaling: %+v, Abs: %v\n", v, v.Abs())
	v.Scale(5)
	fmt.Printf("After scaling: %+v, Abs: %v\n", v, v.Abs())
	// Output:
	// Before scaling: &{X:3 Y:4}, Abs: 5
	// After scaling: &{X:15 Y:20}, Abs: 25
}

// ---------- 9. 接口 ----------

// Abser 是一组方法签名：有 Abs() float64 方法的类型都算 Abser。
type Abser interface {
	Abs() float64
}

func Example_interfaces() {
	var a Abser
	f := MyFloat(-math.Sqrt2)
	v := VertexP{3, 4}

	// MyFloat 有值接收者的 Abs，实现了 Abser
	a = f
	fmt.Println(a.Abs())

	// *VertexP 有指针接收者的 Abs，实现了 Abser
	a = &v
	fmt.Println(a.Abs())

	// a = v 编译不过：VertexP（不是 *VertexP）没有 Abs 方法

	// Output:
	// 1.4142135623730951
	// 5
}

// ---------- 10. 接口是隐式实现的 ----------

// I 只要求一个方法 M。
type I interface {
	M()
}

// T 有 M 方法，所以 T 实现了 I，不用写 implements 之类的声明。
type T struct {
	S string
}

func (t T) M() {
	fmt.Println(t.S)
}

func Example_implicitInterfaces() {
	var i I = T{"hello"}
	i.M()
	// Output: hello
}

// ---------- 11. 接口值 ----------

// TP 的 M 是指针接收者，并且处理了接收者是 nil 的情况（第 12 页要用）。
type TP struct {
	S string
}

func (t *TP) M() {
	if t == nil {
		fmt.Println("<nil>")
		return
	}
	fmt.Println(t.S)
}

// F 是另一个实现了 I 的类型。
type F float64

func (f F) M() {
	fmt.Println(f)
}

// describe 打印接口值里装的（值, 具体类型）。
func describe(i I) {
	fmt.Printf("(%v, %T)\n", i, i)
}

func Example_interfaceValues() {
	var i I

	i = &TP{"Hello"}
	describe(i)
	i.M()

	i = F(math.Pi)
	describe(i)
	i.M()
	// Output:
	// (&{Hello}, *methods_test.TP)
	// Hello
	// (3.141592653589793, methods_test.F)
	// 3.141592653589793
}

// ---------- 12. 底层值为 nil 的接口值 ----------

func Example_interfaceValuesWithNil() {
	var i I

	var t *TP
	i = t
	describe(i)
	i.M()

	i = &TP{"hello"}
	describe(i)
	i.M()
	// Output:
	// (<nil>, *methods_test.TP)
	// <nil>
	// (&{hello}, *methods_test.TP)
	// hello
}

// 补充：装着 nil 指针的接口值，它本身不等于 nil。这是 Go 最常见的坑之一。
func Example_nilPointerInInterface() {
	var t *TP
	var i I = t
	fmt.Println(t == nil)
	fmt.Println(i == nil)
	// Output:
	// true
	// false
}

// ---------- 13. nil 接口值 ----------

// 什么都没装的接口值是 nil。在它上面调用方法会 panic，所以这里只打印不调用。
func Example_nilInterfaceValues() {
	var i I
	describe(i)
	fmt.Println(i == nil)
	// Output:
	// (<nil>, <nil>)
	// true
}

// ---------- 14. 空接口 ----------

// describeAny 接受任何类型：interface{}（也写作 any）没有要求任何方法。
func describeAny(i any) {
	fmt.Printf("(%v, %T)\n", i, i)
}

func Example_emptyInterface() {
	var i interface{}
	describeAny(i)

	i = 42
	describeAny(i)

	i = "hello"
	describeAny(i)
	// Output:
	// (<nil>, <nil>)
	// (42, int)
	// (hello, string)
}

// ---------- 15. 类型断言 ----------

func Example_typeAssertions() {
	var i interface{} = "hello"

	s := i.(string)
	fmt.Println(s)

	s, ok := i.(string)
	fmt.Println(s, ok)

	f, ok := i.(float64)
	fmt.Println(f, ok)

	// f = i.(float64) 不带 ok 的断言失败会 panic，这里不运行，讲解里贴了报错

	// Output:
	// hello
	// hello true
	// 0 false
}

// ---------- 16. 类型选择 ----------

func do(i interface{}) {
	switch v := i.(type) {
	case int:
		fmt.Printf("Twice %v is %v\n", v, v*2)
	case string:
		fmt.Printf("%q is %v bytes long\n", v, len(v))
	default:
		fmt.Printf("I don't know about type %T!\n", v)
	}
}

func Example_typeSwitches() {
	do(21)
	do("hello")
	do(true)
	// Output:
	// Twice 21 is 42
	// "hello" is 5 bytes long
	// I don't know about type bool!
}

// ---------- 17. Stringer ----------

// Person 实现了 fmt.Stringer，fmt 打印它时会调用 String。
type Person struct {
	Name string
	Age  int
}

func (p Person) String() string {
	return fmt.Sprintf("%v (%v years)", p.Name, p.Age)
}

func Example_stringers() {
	a := Person{"Alice", 42}
	z := Person{"Bob", 9001}
	fmt.Println(a, z)
	// Output: Alice (42 years) Bob (9001 years)
}

// ---------- 19. 错误 ----------

// MyError 实现了 error 接口：有 Error() string 方法。
type MyError struct {
	When time.Time
	What string
}

func (e *MyError) Error() string {
	return fmt.Sprintf("at %v, %s",
		e.When, e.What)
}

func run() error {
	return &MyError{
		time.Now(),
		"it didn't work",
	}
}

func Example_errors() {
	// 输出里有当前时间，每次都不同，所以不写 Output，只编译不运行
	if err := run(); err != nil {
		fmt.Println(err)
	}
}

// ---------- 21. Reader ----------

func Example_readers() {
	r := strings.NewReader("Hello, Reader!")

	b := make([]byte, 8)
	for {
		n, err := r.Read(b)
		fmt.Printf("n = %v err = %v b = %v\n", n, err, b)
		fmt.Printf("b[:n] = %q\n", b[:n])
		if err == io.EOF {
			break
		}
	}
	// Output:
	// n = 8 err = <nil> b = [72 101 108 108 111 44 32 82]
	// b[:n] = "Hello, R"
	// n = 6 err = <nil> b = [101 97 100 101 114 33 32 82]
	// b[:n] = "eader!"
	// n = 0 err = EOF b = [101 97 100 101 114 33 32 82]
	// b[:n] = ""
}

// ---------- 24. 图像 ----------

func Example_images() {
	m := image.NewRGBA(image.Rect(0, 0, 100, 100))
	fmt.Println(m.Bounds())
	fmt.Println(m.At(0, 0).RGBA())
	// Output:
	// (0,0)-(100,100)
	// 0 0 0 0
}
