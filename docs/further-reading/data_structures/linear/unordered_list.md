# 拓展阅读：无序列表 UnorderedList（链表）

## 涉及的知识点：找不到元素时怎么抛异常

`index(item)` 找不到元素时，按本仓库的约定要和 `list.index` 一样抛 `ValueError`。

### 1. 只在末尾抛一次就够了

```python
def index(self, item: T) -> int:
    current = self.head
    cnt = 0
    while current is not None:
        if current.data == item:
            return cnt
        cnt += 1
        current = current.next
    # 空列表时循环一次都不执行，也会走到这里，所以不用单独判断
    raise ValueError(f"{item!r} is not in list")
```

容易多写一个开头的空列表判断：

```python
if self.head is None:
    raise ValueError
```

| 写法 | 什么时候触发 |
|---|---|
| 开头的 `if self.head is None: raise ValueError` | 只有空列表 |
| 末尾的 `raise ValueError(...)` | 循环走完都没找到，空列表也算 |

开头那句管的情况被末尾那句完全包含了，删掉以后行为一样。

另一个常见错误是末尾写成 `return cnt`：找不到时会返回列表长度，比如 `[1, 2, 3]` 里找 9 返回 3，看起来像个正常下标，调用的人发现不了出错。

### 2. 带不带说明信息

```python
# 抛出的异常没有说明
raise ValueError

# 带一句说明
raise ValueError("9 is not in list")
```

`raise ValueError` 不加括号时，Python 会自动变成 `ValueError()`：类型一样，信息为空。两种写法报错时显示：

```
ValueError
ValueError: 9 is not in list
```

用 `except ValueError as e` 都能接住，区别在 `str(e)`：一个是 `''`，一个是 `'9 is not in list'`。带上信息，一眼就能看出是哪个值没找到。

### 3. `{item!r}` 是什么

f-string 里的 `!r` 表示用 `repr(item)` 而不是 `str(item)` 来显示，字符串的区别最明显：

| 写法 | 结果 |
|---|---|
| `f"{item} is not in list"`，`item = 'dog'` | `dog is not in list` |
| `f"{item!r} is not in list"`，`item = 'dog'` | `'dog' is not in list` |
| `f"{item!r} is not in list"`，`item = 'dog '` | `'dog ' is not in list` |

加了引号能看出它是字符串，也能看清首尾有没有多余的空格。

`list.index` 自己就是这么显示的：`[1, 2, 3].index(9)` 报 `9 is not in list`，`['a'].index('dog')` 报 `'dog' is not in list`。
本仓库的 `UnorderedList.index` 用同样的格式，报错和内置 list 一致。

## 参考

- 《Python数据结构与算法分析》：[实现无序列表：链表](https://runestone.academy/ns/books/published/pythonds/BasicDS/ImplementinganUnorderedListLinkedLists.html)
- 《Hello 算法》：[链表](https://www.hello-algo.com/chapter_array_and_linkedlist/linked_list/)
- Python 官方文档：[raise 语句](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement)
- Python 官方文档：[f-string 的 `!r` 转换](https://docs.python.org/3/reference/lexical_analysis.html#formatted-string-literals)
- Python 官方文档：[list.index](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists)
