# 学习记录

按天记哪天写了哪些数据结构和算法，新的一天写在最上面。

- 日期：已经提交的按 git 提交时间，没提交的按写的那天。
- 括号里是提交号，`git show 提交号` 可以看当时写了什么。
- 不是自己写的（agent 按要求写的或改的）单独标出来。
- 第一次没写好的，复习见 [review.md](review.md)。

## 2026-12-08

自己写的：

- 双端队列 Deque：全部方法（2438f60）
- 无序列表 UnorderedList：`insert`、`remove`（2438f60）
- 列表求和 `listsum`：递归版。空列表还没处理，按约定要返回 0
- 顺序查找 `sequentialSearch`、`orderedSequentialSearch`。有序版第一次死循环、判断写反，改好了
- 二分查找 `binarySearch`：循环版。第一次只记了 `mid`、没圈住范围，改成用 `first`、`last` 以后对了

agent 写的或改的：

- 按要求改过 Deque 和 UnorderedList 的 `remove`（2438f60）
- 按要求写了 `Maze.__init__`（读迷宫文件），以及 `to_str.py` 里检查参数的 `_check`；
  `toStr`、`toStrStack` 的函数体写过一版，后来清空了，自己重写
- 单元测试：Queue、Deque、UnorderedList 除 `remove` 以外的操作、`listsum`、
  顺序查找、`Maze.__init__`

## 2026-12-07

- 栈 Stack：全部方法，带测试（47193a7）
- 队列 Queue：全部方法（7797cdf）
- 无序列表 UnorderedList 和节点 Node：`add`、`append`、`search`、`index`、`isEmpty`、`size`，
  以及 Node 的 4 个方法（d47cf3f）
