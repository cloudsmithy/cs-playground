package concurrency_test

import (
	"fmt"
	"sync"
	"time"
)

// ---------- 1. goroutine ----------

func say(s string) {
	for i := 0; i < 5; i++ {
		time.Sleep(100 * time.Millisecond)
		fmt.Println(s)
	}
}

// go f(x) 新开一个 goroutine 运行 f(x)，当前 goroutine 不等它，接着往下走。
func Example_goroutines() {
	// 两个 goroutine 交替打印，先后顺序每次可能不同，所以不写 Output，只编译不运行
	go say("world")
	say("hello")
}

// ---------- 2. channel ----------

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

// ---------- 3. 带缓冲的 channel ----------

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

// ---------- 4. range 和 close ----------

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

// v, ok := <-ch：ok 是 false 说明 channel 已经关了、里面也没值了。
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

// ---------- 5. select ----------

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

// ---------- 6. 默认选择 ----------

// select 里有 default：别的 case 都没准备好，就走 default，不阻塞。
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

// ---------- 9. sync.Mutex ----------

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

// Tour 原版用 time.Sleep(time.Second) 等 goroutine 跑完；这里改用 sync.WaitGroup，
// 等的时间刚好够、结果也固定，所以能写 Output。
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
