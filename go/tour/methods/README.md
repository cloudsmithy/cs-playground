# 第 4 章 方法和接口

对应 Go Tour 的 [Methods and interfaces](https://go.dev/tour/methods/1)（中文版《Go 语言之旅》：[方法和接口](https://tour.go-zh.org/methods/1)）。

这一章是 Go 和 Python 差别最大的地方：Go 没有类，靠「给类型加方法」和「接口」来组织代码。学完这一章要能回答三个问题：

1. 方法的接收者用值还是用指针，有什么区别？
2. 一个类型怎么算「实现了某个接口」？
3. 接口值里到底装着什么，为什么「装着 nil 指针的接口」不等于 nil？

后半章是标准库里最常用的几个接口：`fmt.Stringer`、`error`、`io.Reader`、`image.Image`，各配一道练习。

示例代码都在 [example_test.go](example_test.go)，每个示例末尾的 `// Output:` 是真实输出，`go test` 会逐字核对。练习一题一个文件，函数体是 `panic("TODO: 自己实现")`，等你来写。

```bash
cd go
# 跑这一章全部示例，-v 显示每个示例的名字
go test ./tour/methods -v
# 只跑一个示例
go test ./tour/methods -v -run Example_pointerReceivers
```

> **关于改名**：Tour 好几页都各自定义了 `Vertex`、`MyFloat`、`I`、`T`。本仓库把这一章的示例放进同一个包，同名的类型会冲突，所以改了名：
>
> | 本仓库的名字 | 对应 Tour 的哪几页 | 区别 |
> |---|---|---|
> | `Vertex` | 第 1、4、6、7 页的 `Vertex` | `Abs` 是值接收者，`Scale` 是指针接收者 |
> | `VertexP` | 第 8、9 页的 `Vertex` | `Abs` 和 `Scale` 都是指针接收者 |
> | `AbsFunc`、`ScaleFunc` | 第 2、5 页的 `Abs`、`Scale` 函数 | 函数名和方法名重了，加了 `Func` 后缀（第 6、7 页 Tour 自己就这么叫） |
> | `T` | 第 10 页的 `T` | 值接收者的 `M` |
> | `TP` | 第 11、12 页的 `T` | 指针接收者的 `M`，并且处理了接收者是 nil 的情况 |
> | `describeAny` | 第 14 页的 `describe` | 参数是空接口，和第 11 页的 `describe(i I)` 区分开 |

---

## 1. 方法

[Tour 第 1 页](https://go.dev/tour/methods/1)

Go 没有类，但可以给类型定义**方法**：方法就是带「接收者」的函数，接收者写在 `func` 和方法名之间。

```go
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
```

`func (v Vertex) Abs()` 读作「类型 Vertex 的方法 Abs，接收者叫 v」。

**和 Python 比**：接收者 `v` 就是 Python 的 `self`，只是 Go 要你自己起名字（习惯用类型名的首字母小写，不用 `self`、`this`），而且方法写在类型定义的**外面**，不是缩进在 `class` 里面。

```python
class Vertex:
    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def abs(self) -> float:
        return math.sqrt(self.x**2 + self.y**2)
```

## 2. 方法就是函数

[Tour 第 2 页](https://go.dev/tour/methods/2)

方法只是「第一个参数换了个地方写」的函数。下面这个普通函数和 `Vertex.Abs` 做的事完全一样：

```go
func AbsFunc(v Vertex) float64 {
	return math.Sqrt(v.X*v.X + v.Y*v.Y)
}

func Example_methodsAreFunctions() {
	v := Vertex{3, 4}
	fmt.Println(AbsFunc(v))
	// Output: 5
}
```

**和 Python 比**：Python 里 `v.abs()` 也就是 `Vertex.abs(v)`，一个道理。Go 里也能这么写：`Vertex.Abs(v)`，叫「方法表达式」，平时很少用。

## 3. 方法（续）：给非结构体类型加方法

[Tour 第 3 页](https://go.dev/tour/methods/3)

不只是结构体，**任何自己定义的类型**都能加方法：

```go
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
```

限制：接收者的类型必须**在同一个包里定义**。`float64` 是内置类型，不能直接给它加方法，所以要先 `type MyFloat float64` 定义一个新类型。

**和 Python 比**：Python 可以给已有的类塞方法（monkey patch），Go 不行，别的包的类型（包括 `int`、`string`）一律不能加方法。

## 4. 指针接收者

[Tour 第 4 页](https://go.dev/tour/methods/4)

接收者可以是指针 `*Vertex`。**指针接收者的方法能改调用者本身**，值接收者的方法拿到的只是副本：

```go
// Scale 是指针接收者的方法：改的是调用者本身。
func (v *Vertex) Scale(f float64) {
	v.X = v.X * f
	v.Y = v.Y * f
}

// ScaleCopy 是值接收者的方法：改的只是副本，调用者不变。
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
```

Tour 这一页让你「把 `*` 去掉试试」，本仓库直接写成了 `ScaleCopy` 对比：同样乘 10，`Scale` 之后长度变成 50，`ScaleCopy` 之后还是 5。

**和 Python 比**：这是最容易想当然的地方。Python 的 `self` **永远是引用**，方法里改 `self.x` 一定改到对象本身。Go 的值接收者是**整个结构体复制一份**，方法里怎么改都只改副本。想改调用者，接收者必须是指针。

## 5. 指针和函数

[Tour 第 5 页](https://go.dev/tour/methods/5)

把 `Scale` 改写成普通函数，参数也必须是指针，调用时要写 `&v` 取地址：

```go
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
```

如果参数写成 `v Vertex`（不带 `*`），函数里改的同样是副本，调用者不变。

## 6. 方法和指针重定向

[Tour 第 6 页](https://go.dev/tour/methods/6)

函数和方法在这里有个区别：

- 参数是指针的**函数**，必须传指针：`ScaleFunc(v, 5)` 编译不过，要写 `ScaleFunc(&v, 5)`。
- 接收者是指针的**方法**，传值也行：`v.Scale(5)` 会被 Go 自动改成 `(&v).Scale(5)`。

```go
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
```

`v` 是值，`p` 是指针，两个都能调 `Scale`。打印时指针前面带 `&`。

自动取地址的前提是**能取到地址**。直接在一个字面量上调指针方法就不行：`Vertex{3, 4}.Scale(2)` 报错：

```
./main.go:4:28: cannot call pointer method Scale on Vertex
```

## 7. 方法和指针重定向（续）

[Tour 第 7 页](https://go.dev/tour/methods/7)

反过来也一样：

- 参数是值的**函数**，必须传值：`AbsFunc(p)` 编译不过，要写 `AbsFunc(*p)`。
- 接收者是值的**方法**，传指针也行：`p.Abs()` 会被自动改成 `(*p).Abs()`。

```go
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
```

一句话总结第 6、7 页：**调方法时，值和指针 Go 会帮你自动转；调函数时不会。**

## 8. 选值接收者还是指针接收者

[Tour 第 8 页](https://go.dev/tour/methods/8)

用指针接收者的两个理由：

1. 方法要**改**接收者。
2. 结构体很大，每次调用都复制一份太浪费。

而且，**一个类型的方法最好统一**：要么全是值接收者，要么全是指针接收者，不要混用（第 9 页会看到混用带来的麻烦）。

```go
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
```

`Abs` 不改接收者，但为了和 `Scale` 统一，也写成了指针接收者。`%+v` 打印结构体时会带上字段名。

> 本仓库前面的 `Vertex` 故意混用了（`Abs` 是值、`Scale` 是指针），只是为了把 Tour 前几页放在一起演示，自己写代码别这么干。

## 9. 接口

[Tour 第 9 页](https://go.dev/tour/methods/9)

**接口类型**是一组方法签名。哪个类型有这些方法，它的值就能放进这个接口类型的变量里：

```go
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
```

注意最后那行注释。`VertexP` 的 `Abs` 是**指针接收者**，所以实现 `Abser` 的是 `*VertexP`，不是 `VertexP`。把值 `v` 放进去：

```
./main.go:6:51: cannot use v (variable of struct type Vertex) as Abser value in assignment: Vertex does not implement Abser (method Abs has pointer receiver)
```

（报错里是 `Vertex`，因为这是按 Tour 原样写的小程序跑出来的。）

第 6 页说调方法时值和指针会自动转，为什么这里不转？因为接口里存的是一份值，不一定能取到它的地址，所以 Go 规定：**指针接收者的方法只属于指针类型**。值接收者的方法则值和指针都有。

| 方法的接收者 | `T` 实现了接口吗 | `*T` 实现了接口吗 |
|---|---|---|
| 值 `(t T)` | 是 | 是 |
| 指针 `(t *T)` | **否** | 是 |

## 10. 接口是隐式实现的

[Tour 第 10 页](https://go.dev/tour/methods/10)

Go 里**不用声明**「我实现了某个接口」，没有 `implements` 关键字。方法齐了，就算实现了：

```go
type I interface {
	M()
}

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
```

好处是接口和实现完全解耦：别的包可以给你的类型定义接口，你的代码不用改。

**和 Python 比**：

- 很像 Python 的**鸭子类型**：「走起来像鸭子、叫起来像鸭子，就是鸭子」。区别是 Python 运行时才发现方法不存在（`AttributeError`），Go 编译时就检查。
- 最像的是 `typing.Protocol`：也是只看方法签名、不用继承。本仓库 Python 部分的 [comparable.py](../../../src/data_structures/comparable.py) 就是一个 Protocol，任何有 `__lt__` 的类型都满足它，由 mypy 在检查时确认。Go 的接口相当于 Protocol + 永远开着的 mypy。

## 11. 接口值

[Tour 第 11 页](https://go.dev/tour/methods/11)

接口值可以想成一个**二元组 `(值, 具体类型)`**。调用接口上的方法，就是调用那个具体类型的同名方法：

```go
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

type F float64

func (f F) M() {
	fmt.Println(f)
}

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
```

- `%T` 打印的是接口里装的**具体类型**。`methods_test` 是示例文件所在的包名，Tour 里是 `main`。
- 同一个变量 `i`，先装 `*TP`，再装 `F`，调 `i.M()` 走的是不同的方法。
- `TP.M` 里多了一段 nil 判断，是给下一页用的，这一页用不到。

## 12. 底层值为 nil 的接口值

[Tour 第 12 页](https://go.dev/tour/methods/12)

接口里装的具体值可以是 nil，比如一个 nil 指针。这时方法照样会被调用，接收者是 nil：

```go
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
```

`(<nil>, *methods_test.TP)`：值是 nil，但类型是有的。所以 `i.M()` 知道该调 `(*TP).M`，进到方法里发现 `t == nil`，打印 `<nil>`。在 Go 里，方法里处理接收者是 nil 的情况是常见写法。

**大坑：这样的接口值本身不等于 nil。**（Tour 没有单独一页，本仓库补了一个示例。）

```go
func Example_nilPointerInInterface() {
	var t *TP
	var i I = t
	fmt.Println(t == nil)
	fmt.Println(i == nil)
	// Output:
	// true
	// false
}
```

接口值只有在**值和类型都是 nil** 时才等于 nil。`i` 的类型是 `*TP`，不是 nil，所以 `i == nil` 是 false。

这个坑最常出现在返回 `error` 的函数里：函数里有一个 `*MyError` 类型的变量，没出错时它是 nil，但把它当 `error` 返回出去，调用方的 `err != nil` 却是 true。Go 官方 FAQ 专门有一条讲这个：[Why is my nil error value not equal to nil?](https://go.dev/doc/faq#nil_error)。规矩是：**没出错就直接 `return nil`，不要返回一个值为 nil 的具体类型变量。**

**和 Python 比**：Python 只有一个 `None`，`x is None` 就是 `x is None`。Go 的「nil 指针」和「nil 接口」是两回事，这是 Python 程序员最容易踩的坑。

## 13. nil 接口值

[Tour 第 13 页](https://go.dev/tour/methods/13)

什么都没装的接口值，值和类型都是 nil。它不知道该调哪个具体类型的方法，所以**调方法会 panic**：

```go
func Example_nilInterfaceValues() {
	var i I
	describe(i)
	fmt.Println(i == nil)
	// Output:
	// (<nil>, <nil>)
	// true
}
```

示例里只打印、不调用，因为 panic 会让 `go test` 失败。Tour 原版接着调了 `i.M()`，跑出来是：

```
(<nil>, <nil>)
panic: runtime error: invalid memory address or nil pointer dereference
[signal SIGSEGV: segmentation violation code=0x2 addr=0x0 pc=0x100e7e9c8]

goroutine 1 [running]:
main.main()
```

和第 12 页对比：

| | 值 | 类型 | `i == nil` | `i.M()` |
|---|---|---|---|---|
| 第 12 页：装着 nil 指针 | nil | `*TP` | false | 调到 `(*TP).M`，接收者是 nil |
| 第 13 页：什么都没装 | nil | nil | true | panic |

**和 Python 比**：相当于 Python 的 `None.m()`，报 `AttributeError: 'NoneType' object has no attribute 'm'`。

## 14. 空接口

[Tour 第 14 页](https://go.dev/tour/methods/14)

一个方法都不要求的接口 `interface{}` 叫**空接口**，任何类型都实现了它，所以它能装任何值。Go 1.18 起它有个别名 `any`，两种写法完全一样：

```go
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
```

`fmt.Println` 能打印任何东西，就是因为它的参数是 `...any`。

**和 Python 比**：相当于类型注解里的 `object`。本仓库 Python 部分的规矩是「什么都能放的地方用 `object`，不用 `Any`」，Go 里对应的就是 `any`。拿到 `any` 以后想用具体类型的功能，要先做类型断言（下一节），和 Python 里拿到 `object` 要先 `isinstance` 一样。

## 15. 类型断言

[Tour 第 15 页](https://go.dev/tour/methods/15)

`t := i.(T)` 断言接口值 `i` 里装的是类型 `T`，并取出那个值：

```go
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
```

两种写法：

| 写法 | 断言成功 | 断言失败 |
|---|---|---|
| `t := i.(T)` | 得到值 | **panic** |
| `t, ok := i.(T)` | 得到值，`ok` 是 true | 不 panic，`t` 是 T 的零值，`ok` 是 false |

上面 `f, ok := i.(float64)` 失败了，所以 `f` 是 float64 的零值 0。不带 `ok` 的写法失败时：

```
panic: interface conversion: interface {} is string, not float64

goroutine 1 [running]:
main.main()
```

`, ok` 这种写法在 Go 里很常见，第 3 章取映射的值 `v, ok := m[key]` 也是同一个套路。

**和 Python 比**：`s, ok := i.(string)` 相当于

```python
if isinstance(i, str):
    s = i
```

区别是 Python 不判断直接用，出错是在用的时候；Go 不带 `ok` 的断言是在断言这一步就 panic。

## 16. 类型选择

[Tour 第 16 页](https://go.dev/tour/methods/16)

要按好几种类型分别处理，用 `switch v := i.(type)`。`.(type)` 只能写在 switch 里：

```go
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
```

在每个 `case` 里，`v` 已经是那个具体类型了：`case int` 里 `v` 是 int，可以 `v*2`；`case string` 里 `v` 是 string，可以 `len(v)`；`default` 里 `v` 和 `i` 一样还是空接口。

**和 Python 比**：相当于一串 `if isinstance(i, int): ... elif isinstance(i, str): ...`，或者 Python 3.10 的 `match i: case int(): ...`。

## 17. Stringer

[Tour 第 17 页](https://go.dev/tour/methods/17)

`fmt` 包里定义了一个最常用的接口：

```go
type Stringer interface {
	String() string
}
```

类型实现了 `String()`，`fmt.Println` 之类的函数打印它时就用这个方法的返回值：

```go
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
```

（Tour 原版用的是小说里的人名，本仓库的规矩是示例数据用 Alice、Bob 这种明显的假名字。）

**和 Python 比**：就是 Python 的 `__str__`。Python 靠特殊方法名约定，Go 靠实现 `fmt.Stringer` 接口，本质一样。

## 18. 练习：Stringer

[Tour 第 18 页](https://go.dev/tour/methods/18)

**题目**：给 `IPAddr` 类型实现 `fmt.Stringer`，让它打印成点分十进制的样子，比如 `IPAddr{1, 2, 3, 4}` 打印成 `1.2.3.4`。

**骨架**：[stringer.go](stringer.go)

```go
type IPAddr [4]byte

func (ip IPAddr) String() string {
	panic("TODO: 自己实现")
}
```

**提示**：

- `IPAddr` 是长度为 4 的 byte 数组，`ip[0]` 到 `ip[3]` 是四个数。
- 拼字符串用 `fmt.Sprintf`，第 1 章讲过的占位符就够用。

**怎么验证**：Tour 的验证代码是这样的，可以照着写进 [stringer_test.go](stringer_test.go)（写成一个 `Example` 函数，或者 `Test` 函数里比较 `ip.String()`）：

```go
hosts := map[string]IPAddr{
	"loopback":  {127, 0, 0, 1},
	"googleDNS": {8, 8, 8, 8},
}
for name, ip := range hosts {
	fmt.Printf("%v: %v\n", name, ip)
}
```

写对了应该打印 `loopback: 127.0.0.1` 和 `googleDNS: 8.8.8.8` 两行。注意 Go 的映射**遍历顺序是随机的**，两行的先后每次可能不同，写 `// Output:` 的话要换成 `// Unordered output:`。

## 19. 错误

[Tour 第 19 页](https://go.dev/tour/methods/19)

Go 用 `error` 值表示错误。`error` 也是一个内置的接口：

```go
type error interface {
	Error() string
}
```

会出错的函数**多返回一个 `error`**，调用方检查它是不是 nil：nil 表示成功，不是 nil 表示失败。

```go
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
```

输出里有当前时间，所以示例没写 `// Output:`。按 Tour 原样写个小程序跑一次（时区设成 UTC）：

```
at 2026-12-08 03:14:47.751411 +0000 UTC m=+0.000118293, it didn't work
```

`fmt.Println(err)` 打印的就是 `err.Error()` 的返回值，和 Stringer 一个道理。

`if err := run(); err != nil { ... }` 是第 2 章讲过的「if 带一个简短语句」，Go 代码里到处都是这个写法。

**和 Python 比**：

| | Python | Go |
|---|---|---|
| 表示出错 | `raise ValueError("...")` | `return 0, errors.New("...")` |
| 处理出错 | `try: ... except ValueError: ...` | `if err != nil { ... }` |
| 自定义错误 | 继承 `Exception` 的类 | 实现了 `Error() string` 的类型 |
| 忘了处理 | 异常一路往上抛，程序崩溃 | 编译器不管，错误被悄悄忽略 |

Go 没有 `try`/`except`，错误就是普通的返回值，每一层都要显式检查。啰嗦，但看代码就知道哪里可能出错。（Go 也有 `panic`，但只用于真正不该发生的情况，比如前面的 nil 接口调方法，不用来做普通的错误处理。）

## 20. 练习：错误

[Tour 第 20 页](https://go.dev/tour/methods/20)

**题目**：把[第 2 章练习](../flowcontrol/README.md)里写的 `Sqrt` 改成返回 `(float64, error)`。参数是负数时返回一个 `ErrNegativeSqrt` 类型的错误，因为负数没有实数平方根。

**骨架**：[errors.go](errors.go)

```go
type ErrNegativeSqrt float64

func (e ErrNegativeSqrt) Error() string {
	panic("TODO: 自己实现")
}

func Sqrt(x float64) (float64, error) {
	panic("TODO: 自己实现")
}
```

**要求**：

- `ErrNegativeSqrt(-2).Error()` 返回 `"cannot Sqrt negative number: -2"`。
- `Sqrt(2)` 返回平方根和 nil；`Sqrt(-2)` 返回 0 和 `ErrNegativeSqrt(-2)`。
- Tour 的验证是 `fmt.Println(Sqrt(2))` 和 `fmt.Println(Sqrt(-2))`，第二行应该打印 `0 cannot Sqrt negative number: -2`。

**提示**：在 `Error` 方法里，**不能直接把 `e` 交给 `fmt.Sprint`**，要先转成 `float64(e)`。

为什么：`e` 的类型是 `ErrNegativeSqrt`，它实现了 `error`。`fmt` 打印一个 `error` 时会调用它的 `Error()` 方法，而你正在写的就是 `Error()`。结果是 `Error` 调 `Sprint`，`Sprint` 又调 `Error`，无限递归。转成 `float64` 以后它就只是个普通数字了。

真这么写的话，`go vet` 会提前指出来（本仓库提交前会跑 `go vet`）：

```
./main.go:4:50: fmt.Sprint arg e causes recursive call to (demo/recur.ErrNegativeSqrt).Error method
```

不管它硬跑，栈会撑爆（输出很长，只贴开头）：

```
runtime: goroutine stack exceeds 1000000000-byte limit
runtime: sp=0x140201603a0 stack=[0x14020160000, 0x14040160000]
fatal error: stack overflow
```

## 21. Reader

[Tour 第 21 页](https://go.dev/tour/methods/21)

`io` 包的 `io.Reader` 接口表示「可以从里面读数据的东西」：文件、网络连接、字符串、压缩流……都实现了它。它只有一个方法：

```go
func (T) Read(b []byte) (n int, err error)
```

`Read` 把数据读进你给的切片 `b`，返回读了几个字节 `n`。读到头时返回错误 `io.EOF`。

```go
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
```

一行一行看：

1. `"Hello, Reader!"` 一共 14 个字节，`b` 只有 8 个位置。第一次读满 8 个：`Hello, R`。
2. 第二次只剩 6 个：`eader!`。注意 `b` 的后两个位置**还是上一次的旧数据** `32 82`（空格和 R），所以只能看 `b[:n]`，不能看整个 `b`。
3. 第三次没东西了：`n = 0`，`err = EOF`，循环结束。

**和 Python 比**：相当于 Python 文件对象的 `f.read(8)`。区别有两点：

- Python 的 `read(8)` 每次**返回一个新的** bytes；Go 的 `Read` 是**往你给的切片里填**，不分配新内存，所以要用返回的 `n` 判断填了多少。
- Python 读到头返回空的 `b""`；Go 返回 `io.EOF` 这个错误值。

## 22. 练习：Reader

[Tour 第 22 页](https://go.dev/tour/methods/22)

**题目**：实现一个 `Reader`，**无限地**产生字节 `'A'`，读多少都给。

**骨架**：[reader.go](reader.go)

```go
type MyReader struct{}

func (MyReader) Read(b []byte) (int, error) {
	panic("TODO: 自己实现")
}
```

接收者只写了类型 `MyReader`、没写名字，因为方法里用不到接收者，Go 允许省略名字。

**提示**：

- `Read` 的任务是「把 `b` 填满，返回填了几个」。
- 永远读不完，所以永远不返回 `io.EOF`。

**怎么验证**：用 Tour 自带的检查函数 `reader.Validate`，本仓库复制在 [internal/reader](../internal/reader/validate.go)。在 [reader_test.go](reader_test.go) 里导入它：

```go
import "github.com/cloudsmithy/cs-playground/go/tour/internal/reader"
```

调用 `reader.Validate(MyReader{})`，写对了打印 `OK!`；写错了会往标准错误打印哪里不对，比如 `got byte 0 at offset 0, want 'A'`。可以把它写进一个 `Example` 函数，`// Output: OK!`。

## 23. 练习：rot13Reader

[Tour 第 23 页](https://go.dev/tour/methods/23)

一个常见的模式：一个 `io.Reader` **包装**另一个 `io.Reader`，在读的过程中把数据改一改。比如 `gzip.NewReader(r)` 包装 `r`，读出来的就是解压后的数据。

**题目**：实现 `rot13Reader`，它包装另一个 `io.Reader`，把读到的**所有字母**都做 [rot13](https://zh.wikipedia.org/wiki/ROT13) 替换：每个字母换成字母表里往后数 13 位的那个，到 z 就绕回 a。大写小写分开转，不是字母的字符不变。

**骨架**：[rot13_reader.go](rot13_reader.go)

```go
type rot13Reader struct {
	r io.Reader
}

func (rr *rot13Reader) Read(b []byte) (int, error) {
	panic("TODO: 自己实现")
}
```

Tour 的验证代码是 `io.Copy(os.Stdout, &r)`，传的是 `&r`，所以这里写成指针接收者。

**提示**：

- 先调用被包装的 `rr.r.Read(b)`，数据就已经在 `b` 里了，再把前 `n` 个字节逐个替换。
- 被包装的 Reader 返回的 `n` 和 `err` 原样返回给调用方。
- 英文字母表正好 26 个，往后数 13 位再数 13 位就回到原处，所以加密和解密是同一个操作。

**怎么验证**：Tour 给的密文是 `"Lbh penpxrq gur pbqr!"`，解出来是一句英文：

```go
s := strings.NewReader("Lbh penpxrq gur pbqr!")
r := rot13Reader{s}
io.Copy(os.Stdout, &r)
```

`rot13Reader` 是小写开头、不导出的，所以测试要写在同一个包里（`package methods`，[rot13_reader_test.go](rot13_reader_test.go) 已经是了）。

## 24. 图像

[Tour 第 24 页](https://go.dev/tour/methods/24)

`image` 包的 `image.Image` 接口表示一张图：

```go
type Image interface {
	ColorModel() color.Model
	Bounds() Rectangle
	At(x, y int) color.Color
}
```

- `ColorModel`：用什么颜色模型（比如 RGBA）。
- `Bounds`：图片的范围，一个矩形。
- `At(x, y)`：坐标 (x, y) 那个像素的颜色。

```go
func Example_images() {
	m := image.NewRGBA(image.Rect(0, 0, 100, 100))
	fmt.Println(m.Bounds())
	fmt.Println(m.At(0, 0).RGBA())
	// Output:
	// (0,0)-(100,100)
	// 0 0 0 0
}
```

`image.NewRGBA` 建一张 100×100 的空白图，每个像素都是全 0（透明的黑色），所以 `At(0, 0).RGBA()` 是四个 0。

## 25. 练习：图像

[Tour 第 25 页](https://go.dev/tour/methods/25)

**题目**：还记得[第 3 章](../moretypes/README.md)的图片生成器 `Pic` 吗？这次不返回二维切片，而是自己定义一个 `Image` 类型，实现 `image.Image` 接口。

**骨架**：[image.go](image.go)

```go
type Image struct{}

func (m Image) ColorModel() color.Model {
	panic("TODO: 自己实现")
}

func (m Image) Bounds() image.Rectangle {
	panic("TODO: 自己实现")
}

func (m Image) At(x, y int) color.Color {
	panic("TODO: 自己实现")
}
```

**提示**：

- `Image` 现在是空结构体，需要什么字段（比如宽、高）自己加。
- `Bounds` 返回 `image.Rect(0, 0, w, h)` 这样的矩形。
- `color.Color` 和 `color.Model` 也是接口，但不用自己实现，用现成的：`ColorModel` 返回 `color.RGBAModel`，`At` 返回 `color.RGBA{v, v, 255, 255}`，`v` 就是第 3 章 `Pic` 里那个像素值。

**怎么验证**：Tour 里是 `pic.ShowImage(m)`，本仓库复制在 [internal/pic](../internal/pic/pic.go)：

```go
import "github.com/cloudsmithy/cs-playground/go/tour/internal/pic"
```

在 Tour 的网页上它会直接显示图片；在本地它只是往标准输出打印一行 `IMAGE:` 加上 PNG 图片的 base64 编码。想看图，把 base64 解码存成文件，比如你在测试里调用了 `pic.ShowImage`：

```bash
go test ./tour/methods -run 你的测试名 -v | sed -n 's/^IMAGE://p' | base64 -d > out.png
open out.png
```

---

## 这一章要记住的

| 规矩 | 违反了会怎样 |
|---|---|
| 值接收者拿到的是副本，想改调用者要用指针接收者 | 不报错，但改了等于没改 |
| 调方法时值和指针会自动转，调函数时不会；字面量上不能调指针方法 | `cannot call pointer method Scale on Vertex` |
| 指针接收者的方法只属于 `*T`，`T` 不算实现了接口 | `Vertex does not implement Abser (method Abs has pointer receiver)` |
| 接口是隐式实现的，方法齐了就算 | 不用写 implements |
| 接口值 = (值, 类型)，两个都是 nil 才等于 nil | 装着 nil 指针的 `error` 不等于 nil，`err != nil` 判断失灵 |
| nil 接口值上调方法 | `panic: runtime error: invalid memory address or nil pointer dereference` |
| 不带 `ok` 的类型断言失败 | `panic: interface conversion: interface {} is string, not float64` |
| `Error()` 里别把自己交给 `fmt.Sprint` | `go vet` 报 recursive call；运行时 `fatal error: stack overflow` |
| 错误是返回值，不是异常 | 忘了检查 `err` 编译器不会提醒 |
| `Read` 往你的切片里填，只看 `b[:n]` | 看整个 `b` 会读到上一次的旧数据 |

下一章：[第 5 章 泛型](../generics/README.md)。

## 参考

- Go Tour：[Methods and interfaces](https://go.dev/tour/methods/1)；中文版：[方法和接口](https://tour.go-zh.org/methods/1)
- Effective Go：[Interfaces](https://go.dev/doc/effective_go#interfaces)、[Interfaces and other types](https://go.dev/doc/effective_go#interfaces_and_types)
- Go 官方博客：[Error handling and Go](https://go.dev/blog/error-handling-and-go)
- Go FAQ：[Why is my nil error value not equal to nil?](https://go.dev/doc/faq#nil_error)
- 标准库文档：[fmt.Stringer](https://pkg.go.dev/fmt#Stringer)、[io.Reader](https://pkg.go.dev/io#Reader)、[image.Image](https://pkg.go.dev/image#Image)
