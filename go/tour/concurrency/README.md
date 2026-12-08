# 第 6 章 并发

对应 Go Tour 的 [Concurrency](https://go.dev/tour/concurrency/1)（中文版《Go 语言之旅》：[并发](https://tour.go-zh.org/concurrency/1)）。

这一章学 Go 最有特色的部分：用 `go` 关键字开 goroutine，用 channel 在 goroutine 之间传数据，用 `select` 同时等好几个 channel，不需要通信、只要互斥的时候用 `sync.Mutex`。有两道练习：等价二叉查找树、Web 爬虫。

示例代码都在 [example_test.go](example_test.go)。每个示例末尾的 `// Output:` 注释就是真实输出，`go test` 会逐字核对，对不上就报错。并发程序的输出经常**不固定**（谁先跑完不一定、时间有出入），这种示例不写 `// Output:`，只编译不运行，每节里会说明为什么。

```bash
cd go
# 跑这一章全部示例，-v 显示每个示例的名字
go test ./tour/concurrency -v
# 加 -race 打开数据竞争检测，并发代码建议都这样跑
go test ./tour/concurrency -v -race
# 只跑一个示例
go test ./tour/concurrency -v -run Example_selectStatement
```

练习的骨架：

| 练习 | 文件 | 测试写在 |
|---|---|---|
| 等价二叉查找树：`Walk`、`Same` | [tree.go](tree.go) | [tree_test.go](tree_test.go) |
| Web 爬虫：`Crawl` | [crawler.go](crawler.go) | [crawler_test.go](crawler_test.go) |

---

## 1. goroutine

[Tour 第 1 页](https://go.dev/tour/concurrency/1)

goroutine 是由 Go 运行时管理的轻量级线程。

```go
go f(x, y, z)
```

就会新开一个 goroutine 去运行 `f(x, y, z)`，当前的 goroutine **不等它**，马上接着往下走。

- `f`、`x`、`y`、`z` 的**求值**发生在当前 goroutine 里，**执行** `f` 才发生在新 goroutine 里。
- 所有 goroutine 在同一个地址空间里跑，访问共享的内存必须同步。`sync` 包提供了工具，不过 Go 里更常用的是下一节的 channel。

```go
func say(s string) {
	for i := 0; i < 5; i++ {
		time.Sleep(100 * time.Millisecond)
		fmt.Println(s)
	}
}

func Example_goroutines() {
	// 两个 goroutine 交替打印，先后顺序每次可能不同，所以不写 Output，只编译不运行
	go say("world")
	say("hello")
}
```

单独写成程序 `go run` 一次的真实输出（每次跑都可能不一样）：

```
hello
world
world
hello
hello
world
world
hello
hello
```

两个地方值得注意：

1. **hello 和 world 谁先谁后不固定**。两个 goroutine 都睡 100 毫秒，醒来谁先打印由调度器决定。
2. **world 只打印了 4 次**。`main` 函数返回，整个程序就结束了，不会等别的 goroutine。`say("hello")` 打完第 5 次，`main` 就返回了，`world` 的第 5 次还没来得及打。极端一点，`go say("world")` 之后 `main` 直接返回：

   ```go
   func main() {
   	go say("world")
   	fmt.Println("main 结束")
   }
   ```

   输出只有一行：

   ```
   main 结束
   ```

   怎么正确地等 goroutine 结束，第 9 节讲 `sync.WaitGroup`。

**和 Python 比**：

| | Go goroutine | Python `threading.Thread` | Python `asyncio` 协程 |
|---|---|---|---|
| 开一个 | `go say("world")` | `threading.Thread(target=say, args=("world",)).start()` | `asyncio.create_task(say("world"))` |
| 能不能多核并行 | 能。运行时把 goroutine 分配到多个系统线程上，默认用满所有 CPU 核 | CPython 有 GIL，同一时间只有一个线程在执行 Python 代码（3.13 开始有实验性的无 GIL 版本） | 不能，单线程里轮流跑 |
| 开销 | 很小，初始栈只有几 KB，开几十万个都正常 | 每个是一个系统线程，开几千个就吃不消了 | 很小 |
| 怎么切换 | 运行时调度，会抢占，不用写 `await` | 操作系统调度 | 协作式，必须写到 `await` 才会让出 |
| 主程序结束时 | 不等，直接退出 | 默认**等**所有非守护线程结束 | `asyncio.run` 结束时取消没跑完的任务 |

一句话：goroutine 写起来像线程（普通函数、不用 `async`/`await`），开销像协程，还能真的多核并行。

## 2. channel

[Tour 第 2 页](https://go.dev/tour/concurrency/2)

channel（信道）是带类型的管道，用 `<-` 发送和接收值：

```go
ch <- v    // 把 v 发送到 ch
v := <-ch  // 从 ch 接收一个值，赋给 v
```

箭头就是数据流动的方向。channel 和 map、切片一样，用之前要 `make`：

```go
ch := make(chan int)
```

默认情况下，**发送和接收都会阻塞，直到另一边也准备好**。所以不用锁、不用条件变量，goroutine 之间就能同步。

下面把一个切片分成两半，两个 goroutine 各算一半的和，再在 `main` 里汇总：

```go
func sum(s []int, c chan int) {
	sum := 0
	for _, v := range s {
		sum += v
	}
	// 把结果发送到 c
	c <- sum
}

func Example_channels() {
	s := []int{7, 2, 8, -9, 4, 0}

	c := make(chan int)
	go sum(s[:len(s)/2], c)
	go sum(s[len(s)/2:], c)
	// 从 c 接收两次。哪个 goroutine 先算完不一定，x、y 的先后会变，所以不写 Output
	x, y := <-c, <-c

	fmt.Println(x, y, x+y)
}
```

前一半 `7 + 2 + 8 = 17`，后一半 `-9 + 4 + 0 = -5`。单独编译成程序连跑 200 次，统计每种输出出现的次数：

```
 199 -5 17 12
   1 17 -5 12
```

总和永远是 12，但 `x`、`y` 谁是谁取决于哪个 goroutine 先发送。绝大多数时候后开的那个先到，但不保证，所以这个示例不能写 `// Output:`。

**和 Python 比**：channel 最像 `queue.Queue`：`ch <- v` 对应 `q.put(v)`，`<-ch` 对应 `q.get()`，都是线程安全的。区别是这一节的**无缓冲** channel 发送方要一直等到有人来接收，相当于一手交钱一手交货；`queue.Queue()` 不限大小，`put` 放进去就走，不等人取。

## 3. 带缓冲的 channel

[Tour 第 3 页](https://go.dev/tour/concurrency/3)

`make` 的第二个参数是缓冲区大小：

```go
ch := make(chan int, 100)
```

- 缓冲区**满了**，发送才阻塞。
- 缓冲区**空了**，接收才阻塞。

```go
func Example_bufferedChannels() {
	// 缓冲区能放 2 个值，没满之前发送不会阻塞
	ch := make(chan int, 2)
	ch <- 1
	ch <- 2
	fmt.Println(<-ch)
	fmt.Println(<-ch)
	// Output:
	// 1
	// 2
}
```

这里只有一个 goroutine，自己发、自己收也没问题，因为两个值都能放进缓冲区。要是发第三个：

```go
func main() {
	ch := make(chan int, 2)
	ch <- 1
	ch <- 2
	ch <- 3
	fmt.Println(<-ch)
}
```

缓冲区满了，`ch <- 3` 等别人来取，可程序里没有别的 goroutine 了，永远等不到。Go 运行时发现**所有 goroutine 都卡住了**，直接报错退出：

```
fatal error: all goroutines are asleep - deadlock!

goroutine 1 [chan send]:
main.main()
	deadlock/main.go:9 +0x58
exit status 2
```

`[chan send]` 说明卡在发送上，`main.go:9` 就是 `ch <- 3` 那一行。

**和 Python 比**：`queue.Queue(maxsize=2)` 满了以后 `put` 也会阻塞。但 Python 不会检测死锁，程序只是一直卡着不动；Go 在所有 goroutine 都卡住时会直接报出来。（只要还有一个 goroutine 能动，比如在 `time.Sleep`，Go 也检测不出来。）

## 4. range 和 close

[Tour 第 4 页](https://go.dev/tour/concurrency/4)

发送方可以 `close(ch)` 关闭 channel，表示「不会再发了」。接收方用第二个返回值判断 channel 是不是关了：

```go
v, ok := <-ch
```

已经关闭、而且缓冲区里也没有值了，`ok` 就是 `false`，`v` 是零值。

`for i := range c` 会不停地从 channel 接收，**直到它被关闭**。

```go
func fibonacciRange(n int, c chan int) {
	x, y := 0, 1
	for i := 0; i < n; i++ {
		c <- x
		x, y = y, x+y
	}
	// 发完了，关掉 channel，接收方的 range 才会结束
	close(c)
}

func Example_rangeAndClose() {
	c := make(chan int, 10)
	go fibonacciRange(cap(c), c)
	for i := range c {
		fmt.Println(i)
	}
	// Output:
	// 0
	// 1
	// 1
	// 2
	// 3
	// 5
	// 8
	// 13
	// 21
	// 34
}
```

- `cap(c)` 是 channel 缓冲区的容量，这里是 10。
- Tour 原版的两个函数都叫 `fibonacci`，这里放在同一个包里，改名成 `fibonacciRange` 和第 5 节的 `fibonacciSelect`。

关闭以后，缓冲区里剩下的值还能取出来；取空了再收，立刻得到零值和 `false`：

```go
func Example_receiveFromClosed() {
	ch := make(chan int, 1)
	ch <- 7
	close(ch)
	// 关了也能把缓冲区里剩下的值取出来
	v, ok := <-ch
	fmt.Println(v, ok)
	// 取空以后再收，立刻得到零值和 false
	v, ok = <-ch
	fmt.Println(v, ok)
	// Output:
	// 7 true
	// 0 false
}
```

三条规矩：

1. **只有发送方才关**，接收方别关。往已经关闭的 channel 发送会 panic：

   ```go
   func main() {
   	ch := make(chan int, 1)
   	close(ch)
   	ch <- 1
   }
   ```

   ```
   panic: send on closed channel

   goroutine 1 [running]:
   main.main()
   	sendclosed/main.go:6 +0x40
   exit status 2
   ```

2. **channel 不像文件，一般不用关**。只有接收方需要知道「没有更多值了」的时候才关，比如要让 `range` 结束。
3. 从 `nil` channel（声明了没 `make`）接收或发送会永远阻塞，所以一定要 `make`。

**和 Python 比**：`queue.Queue` 以前没有「关闭」这回事，习惯是放一个特殊值（比如 `None`）当结束标记。Python 3.13 给它加了 [`shutdown()`](https://docs.python.org/3/library/queue.html#queue.Queue.shutdown)：关了以后 `get` 取完剩下的值就抛 `queue.ShutDown`，和 Go 的 close 很像。

## 5. select

[Tour 第 5 页](https://go.dev/tour/concurrency/5)

`select` 让一个 goroutine 同时等好几个 channel 操作：

- 哪个 case 能执行了，就执行哪个。
- 都不能执行，就阻塞等着。
- 好几个同时能执行，**随机选一个**。

```go
func fibonacciSelect(c, quit chan int) {
	x, y := 0, 1
	for {
		select {
		case c <- x:
			x, y = y, x+y
		case <-quit:
			fmt.Println("quit")
			return
		}
	}
}

func Example_selectStatement() {
	c := make(chan int)
	quit := make(chan int)
	go func() {
		for i := 0; i < 10; i++ {
			fmt.Println(<-c)
		}
		quit <- 0
	}()
	fibonacciSelect(c, quit)
	// Output:
	// 0
	// 1
	// 1
	// 2
	// 3
	// 5
	// 8
	// 13
	// 21
	// 34
	// quit
}
```

一步一步看：

1. 匿名函数在新的 goroutine 里，从 `c` 收 10 个数打印出来，然后往 `quit` 发一个值。
2. `fibonacciSelect` 在当前 goroutine 里循环，每一轮的 `select` 同时等两件事：往 `c` 发下一个数（有人收才能发出去），或者从 `quit` 收到信号。
3. 前 10 轮只有 `c <- x` 能执行；收完 10 个，对面不再从 `c` 收了，改成往 `quit` 发，这时只有 `<-quit` 能执行，打印 `quit` 返回。

这个示例的输出是固定的：打印全在匿名函数那一个 goroutine 里按顺序进行，`quit` 一定在 10 个数之后。

`go func() { ... }()` 是「定义一个匿名函数，立刻用 goroutine 跑它」，Go 里非常常见。最后的 `()` 别忘了，那是调用。

**和 Python 比**：同时等好几件事，`asyncio` 里用 `asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)`；等好几个文件、套接字可读可写，用 `selectors` 模块（底层是操作系统的 select/epoll）。Go 的 `select` 是语言内置的，专门等 channel。

## 6. 默认选择

[Tour 第 6 页](https://go.dev/tour/concurrency/6)

`select` 里的 `default`：别的 case 都没准备好时执行。用它可以做到**不阻塞**地发送或接收：

```go
select {
case i := <-c:
	// 用 i
default:
	// 现在从 c 收会阻塞，先干别的
}
```

```go
func Example_defaultSelection() {
	// 打印的时间每次都有几毫秒的出入，所以不写 Output，只编译不运行
	start := time.Now()
	tick := time.Tick(100 * time.Millisecond)
	boom := time.After(500 * time.Millisecond)
	elapsed := func() time.Duration {
		return time.Since(start).Round(time.Millisecond)
	}
	for {
		select {
		case <-tick:
			fmt.Printf("[%6s] tick.\n", elapsed())
		case <-boom:
			fmt.Printf("[%6s] BOOM!\n", elapsed())
			return
		default:
			fmt.Printf("[%6s]     .\n", elapsed())
			time.Sleep(50 * time.Millisecond)
		}
	}
}
```

- `time.Tick(d)` 返回一个 channel，每隔 d 往里送一个值，像闹钟一样一直响。
- `time.After(d)` 返回一个 channel，过了 d 只送一次值。
- 两个都没响的时候走 `default`，打一个点，睡 50 毫秒再看。

单独写成程序跑一次的真实输出：

```
[    0s]     .
[  51ms]     .
[ 102ms] tick.
[ 102ms]     .
[ 153ms]     .
[ 204ms] tick.
[ 206ms]     .
[ 256ms]     .
[ 307ms] tick.
[ 307ms]     .
[ 358ms]     .
[ 408ms] tick.
[ 408ms]     .
[ 459ms]     .
[ 509ms] BOOM!
```

51ms、204ms、206ms 这些数字每次都会差几毫秒，所以不能写 `// Output:`。而且这个示例要跑 0.5 秒，pre-commit 每次提交都跑测试，不运行它也省时间。

## 7、8. 练习：等价二叉查找树

[Tour 第 7 页](https://go.dev/tour/concurrency/7)、[第 8 页](https://go.dev/tour/concurrency/8)

骨架在 [tree.go](tree.go)，测试自己写在 [tree_test.go](tree_test.go)。

### 题目

同一串值，可以存成形状完全不同的二叉查找树。比如 1, 1, 2, 3, 5, 8, 13 既可以是一棵以 3 为根的树，也可以是以 8 为根的树（Tour 第 7 页有图）。要判断两棵树存的是不是同一串值，在大多数语言里都挺麻烦，这里用 goroutine 和 channel 写一个简单的解法。

树的类型在 `internal/tree` 包里（从 Go Tour 原样复制，见 [../internal/README.md](../internal/README.md)）：

```go
type Tree struct {
	Left  *Tree
	Value int
	Right *Tree
}
```

`tree.New(k)` 造一棵**形状随机、但一定是排好序的**二叉查找树，存着 k, 2k, 3k, …, 10k 这 10 个值。

Tour 第 8 页的四步：

1. 实现 `Walk(t *tree.Tree, ch chan int)`：遍历树 t，把所有值发送到 ch。
2. 测试 `Walk`：新建一个 channel，`go Walk(tree.New(1), ch)` 启动它，再从 ch 读 10 个值打印出来，应该是 1, 2, 3, …, 10。
3. 用 `Walk` 实现 `Same(t1, t2 *tree.Tree) bool`，判断两棵树存的值是不是一样。
4. 测试 `Same`：`Same(tree.New(1), tree.New(1))` 应该是 `true`，`Same(tree.New(1), tree.New(2))` 应该是 `false`。

### 提示

- **按什么顺序走，发出来的值才是从小到大？** 二叉查找树里，左子树都比根小，右子树都比根大。想想先走哪边、什么时候发送根自己的值（这叫「中序遍历」）。
- **空树怎么办？** `t` 可能是 `nil`，子树也可能是 `nil`，递归要有出口。
- **发完要不要 close(ch)？** 想想第 4 节：接收方如果用 `for v := range ch`，不关 channel 它就永远等下去，最后 deadlock。可是在递归函数里关不合适：递归的每一层都会走到函数末尾，你只想在**整棵树**走完以后关一次。可以把递归部分写成另一个小函数，`Walk` 调它走完整棵树，然后再关。
- **Same 怎么比？** 两棵树各开一个 goroutine 去 `Walk`，各用一个 channel，然后两边一个一个地收、一个一个地比。想想：遇到第一个不一样的值能不能马上返回？一边已经关了、另一边还有值，说明什么？`v, ok := <-ch` 的 `ok` 在这里有用。
- **tree.New 是随机的**，同一个 k 每次造出来的形状都不同，但值一样，所以 `Same(tree.New(1), tree.New(1))` 才应该是 true。

### 怎么验证

在 `tree_test.go` 里写测试函数（`func TestWalk(t *testing.T)`、`func TestSame(t *testing.T)`），比如收集 `Walk(tree.New(1), ch)` 发出的值，和 `[]int{1, 2, …, 10}` 比；再测上面两个 `Same` 的例子。然后：

```bash
cd go
go test ./tour/concurrency -v -race -run 'TestWalk|TestSame'
```

还没实现时调用 `Walk` 会 panic：`TODO: 自己实现`。

## 9. sync.Mutex

[Tour 第 9 页](https://go.dev/tour/concurrency/9)

channel 适合 goroutine 之间**传数据**。可如果不需要传数据，只是想保证**同一时间只有一个 goroutine 能动某个变量**呢？这叫互斥（mutual exclusion），提供互斥的东西叫互斥锁（mutex）。

标准库的 `sync.Mutex` 有两个方法：

- `Lock`：加锁。别人已经锁上了，就等到它解锁。
- `Unlock`：解锁。

把要互斥的代码夹在 `Lock` 和 `Unlock` 之间，像 `Inc` 那样；也可以用 `defer` 保证函数返回时一定解锁，像 `Value` 那样。

```go
// SafeCounter 可以被多个 goroutine 同时使用。
type SafeCounter struct {
	mu sync.Mutex
	v  map[string]int
}

// Inc 把 key 的计数加一。
func (c *SafeCounter) Inc(key string) {
	c.mu.Lock()
	// 加了锁，同一时间只有一个 goroutine 能动 c.v
	c.v[key]++
	c.mu.Unlock()
}

// Value 返回 key 当前的计数。
func (c *SafeCounter) Value(key string) int {
	c.mu.Lock()
	// defer 保证函数返回时一定解锁
	defer c.mu.Unlock()
	return c.v[key]
}
```

Tour 原版的 `main` 是这样等 1000 个 goroutine 的：

```go
func main() {
	c := SafeCounter{v: make(map[string]int)}
	for i := 0; i < 1000; i++ {
		go c.Inc("somekey")
	}

	time.Sleep(time.Second)
	fmt.Println(c.Value("somekey"))
}
```

`time.Sleep(time.Second)` 是**猜**：猜 1 秒内 1000 个 goroutine 都跑完了。机器慢的时候可能不够，打印出来不到 1000；机器快的时候又白等了很久。正确的做法是用 `sync.WaitGroup` 数着等：

```go
func Example_mutexCounter() {
	c := SafeCounter{v: make(map[string]int)}
	var wg sync.WaitGroup
	for i := 0; i < 1000; i++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			c.Inc("somekey")
		}()
	}
	wg.Wait()
	fmt.Println(c.Value("somekey"))
	// Output: 1000
}
```

| WaitGroup 的方法 | 作用 |
|---|---|
| `wg.Add(1)` | 要等的 goroutine 加一个。要在 `go` **之前**调用，不能放进 goroutine 里 |
| `wg.Done()` | goroutine 干完了，减一个。用 `defer` 保证一定会调用 |
| `wg.Wait()` | 阻塞，直到计数减到 0 |

等的时间刚好够，结果一定是 1000，所以这个示例能写 `// Output:`，跑起来也不到 1 毫秒。

**不加锁会怎样**：把锁去掉，1000 个 goroutine 同时改同一个 map：

```go
func main() {
	v := make(map[string]int)
	for i := 0; i < 1000; i++ {
		go func() { v["somekey"]++ }()
	}
	time.Sleep(time.Second)
	fmt.Println(v["somekey"])
}
```

真实运行，程序直接崩了：

```
fatal error: concurrent map writes

goroutine 19 [running]:
internal/runtime/maps.fatal({0x104b24c82?, 0x0?})
	GOROOT/src/runtime/panic.go:1046 +0x20
main.main.func1()
	nomutex/main.go:11 +0x34
created by main.main in goroutine 1
	nomutex/main.go:11 +0x30
```

Go 的 map **不是并发安全的**，运行时检测到多个 goroutine 同时写，直接 fatal error。普通的 int 变量没有这个检测，同时改只会得到错的结果、不报错，更难发现。所以并发代码要用 `-race` 跑测试，Go 的竞争检测器会把这种情况找出来（见参考里的 Data Race Detector）。

**和 Python 比**：

| Go | Python |
|---|---|
| `var mu sync.Mutex`、`mu.Lock()`、`mu.Unlock()` | `lock = threading.Lock()`、`lock.acquire()`、`lock.release()` |
| `mu.Lock(); defer mu.Unlock()` | `with lock:` |
| `wg.Add(1)`、`go f()`、`wg.Wait()` | 每个线程 `t.start()`，最后挨个 `t.join()`；或者用 `concurrent.futures` 等所有 future 完成 |

别以为 Python 有 GIL 就不用加锁：`d[k] += 1` 是「读、加、写」三步，两个线程可能在中间切换，照样会少算。

## 10. 练习：Web 爬虫

[Tour 第 10 页](https://go.dev/tour/concurrency/10)

骨架在 [crawler.go](crawler.go)，测试自己写在 [crawler_test.go](crawler_test.go)。

### 题目

用 Go 的并发特性，让一个网络爬虫**并行**地抓取网页。改 `Crawl` 函数，做到两点：

1. 并行抓取 URL。
2. 同一个 URL 不抓两次。

`crawler.go` 里的东西：

| 名字 | 是什么 |
|---|---|
| `Fetcher` 接口 | 有一个方法 `Fetch(url) (body, urls, err)`：抓一个网页，返回网页内容和上面的链接 |
| `Crawl(url, depth, fetcher)` | 从 url 开始递归地抓，最多往下 depth 层。**这是 Tour 给的起点代码**：串行、会重复抓，你要改的就是它 |
| `fakeFetcher`、`fetcher` | 题目自带的**假数据**：一个 map，写死了 4 个网页和它们之间的链接，`Fetch` 只是查这个 map，不真的联网 |

为什么用假数据：这道题练的是并发和去重，真去联网的话，网速、网站能不能打开都会干扰结果。用写死的网页，每次跑的输入都一样，只看你的并发逻辑对不对。`https://golang.org/cmd/` 被链接了、但数据里没有，抓它会返回 `not found` 错误，顺便练一下出错的情况。

### 起点代码的问题

起点代码照 Tour 的 `main` 那样调用 `Crawl("https://golang.org/", 4, fetcher)`，真实输出：

```
found: https://golang.org/ "The Go Programming Language"
found: https://golang.org/pkg/ "Packages"
found: https://golang.org/ "The Go Programming Language"
found: https://golang.org/pkg/ "Packages"
not found: https://golang.org/cmd/
not found: https://golang.org/cmd/
found: https://golang.org/pkg/fmt/ "Package fmt"
found: https://golang.org/ "The Go Programming Language"
found: https://golang.org/pkg/ "Packages"
found: https://golang.org/pkg/os/ "Package os"
found: https://golang.org/ "The Go Programming Language"
found: https://golang.org/pkg/ "Packages"
not found: https://golang.org/cmd/
```

数据里一共只有 4 个网页，却抓了 13 次：首页抓了 4 次，`/pkg/` 抓了 4 次，`/cmd/` 失败了 3 次。而且一个抓完才抓下一个，全是串行的。

### 提示

- **记住哪些抓过了**：用一个 map 记录抓过的 URL。但第 9 节说过，**map 不是并发安全的**，好几个 goroutine 同时读写会出错，要用 `sync.Mutex` 保护。可以仿照 `SafeCounter`，把 map 和锁放进一个结构体。
- **「查有没有抓过」和「标记成抓过」要在同一次加锁里做完**。如果先加锁查、解锁，再加锁标记，两个 goroutine 可能同时查到「没抓过」，结果还是抓了两次。
- **并行**：对页面上的每个链接，开一个 goroutine 去 `Crawl`，而不是在当前 goroutine 里一个个递归。
- **等所有 goroutine 结束**：开了 goroutine，`Crawl` 自己就会先返回了；最外层要等所有抓取都结束，用 `sync.WaitGroup`（第 9 节）。想想 `wg` 要怎么传给递归的每一层，`Add` 放在 `go` 之前。
- **depth 照样要限制**：去重和深度限制是两回事，两个都要有。
- 改完以后输出的**顺序**每次都可能不一样，这很正常；但每个 URL 应该只出现一次。

### 怎么验证

在 `crawler_test.go` 里调用 `Crawl("https://golang.org/", 4, fetcher)`（测试文件和 `crawler.go` 是同一个包，能直接用小写的 `fetcher`），一定要加 `-race`：

```bash
cd go
go test ./tour/concurrency -v -race -run TestCrawl
```

想在测试里检查「每个 URL 只抓了一次」，可以自己写一个记录调用次数的 Fetcher（实现 `Fetch` 方法、内部转给 `fetcher`、每次调用记一笔），传给 `Crawl`。这就是接口的好处：`Crawl` 只认 `Fetcher` 接口，换什么实现都行。

## 11. 接下来去哪

[Tour 第 11 页](https://go.dev/tour/concurrency/11)

Go Tour 到这里就全部结束了。Tour 推荐的下一步：

- [Go 文档首页](https://go.dev/doc/)：参考、教程、视频都在这里。
- [How to Write Go Code](https://go.dev/doc/code)：怎么组织 Go 代码、module 和包是怎么回事。
- [标准库文档](https://pkg.go.dev/std)：查标准库。
- [Go 语言规范](https://go.dev/ref/spec)：讲语言本身，写得比想象中好读。
- 并发：
  - Go Concurrency Patterns：[视频](https://www.youtube.com/watch?v=f6kdp27TYZs)、[幻灯片](https://go.dev/talks/2012/concurrency.slide)
  - Advanced Go Concurrency Patterns：[视频](https://www.youtube.com/watch?v=QDDwwePbDtw)、[幻灯片](https://go.dev/talks/2013/advconc.slide)
  - [Share Memory By Communicating](https://go.dev/doc/codewalk/sharemem/) 代码导读
- 写 Web 程序：[Writing Web Applications](https://go.dev/doc/articles/wiki/) 教程。
- [First Class Functions in Go](https://go.dev/doc/codewalk/functions/) 代码导读：从另一个角度看 Go 的函数类型。
- [Go 博客](https://go.dev/blog/)：大量深入的文章。

Tour 之外，强烈推荐 [Effective Go](https://go.dev/doc/effective_go)：怎么写出地道的 Go 代码，并发那一节和这一章正好接上。

---

## 这一章要记住的

| 规矩 | 违反了会怎样 |
|---|---|
| `main` 返回，程序就结束，不等别的 goroutine | goroutine 的活没干完就没了，比如 `world` 少打一次 |
| 等 goroutine 用 `sync.WaitGroup`，不要用 `time.Sleep` 猜 | 机器慢时没等够，结果不对；机器快时白等 |
| `wg.Add(1)` 放在 `go` 之前 | 放进 goroutine 里，`Wait` 可能在 `Add` 之前就返回了 |
| channel 用前要 `make` | `nil` channel 收发永远阻塞 |
| 无缓冲 channel 收发两边要同时准备好；带缓冲的满了才阻塞发送 | 所有 goroutine 都卡住：`fatal error: all goroutines are asleep - deadlock!` |
| 只有发送方 `close`，关了不能再发 | `panic: send on closed channel` |
| `range ch` 要等 channel 被关才结束 | 不关就永远等下去，最后 deadlock |
| `v, ok := <-ch`，`ok` 为 false 表示关了、取空了 | 不看 `ok` 会把零值当成真数据 |
| `select` 好几个 case 都能执行时随机选一个；有 `default` 就不阻塞 | 依赖 case 的顺序会出错 |
| map 不是并发安全的，多个 goroutine 读写要加锁 | `fatal error: concurrent map writes` |
| 并发代码用 `go test -race` 跑 | 普通变量的数据竞争不报错，只会悄悄算错 |

上一章：[第 5 章 泛型](../generics/README.md)。回到 [Go Tour 总目录](../README.md)。

## 参考

- Go Tour：[Concurrency](https://go.dev/tour/concurrency/1)；中文版：[并发](https://tour.go-zh.org/concurrency/1)
- Effective Go：[Concurrency](https://go.dev/doc/effective_go#concurrency)
- Go 博客：[Share Memory By Communicating](https://go.dev/blog/codelab-share)、[Go Concurrency Patterns: Pipelines and cancellation](https://go.dev/blog/pipelines)、[Introducing the Go Race Detector](https://go.dev/blog/race-detector)
- Go 文档：[Data Race Detector](https://go.dev/doc/articles/race_detector)、[The Go Memory Model](https://go.dev/ref/mem)
- 标准库：[sync](https://pkg.go.dev/sync)（Mutex、WaitGroup）
- Python 对照：[queue](https://docs.python.org/3/library/queue.html)、[threading](https://docs.python.org/3/library/threading.html)
