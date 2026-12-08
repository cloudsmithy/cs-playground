"""整数转任意进制字符串 toStr：把非负整数写成 2~16 进制的字符串。

比如 10 转成十进制是 ``"10"``，转成二进制是 ``"1010"``，255 转成十六进制是 ``"FF"``。
数位用 ``"0123456789ABCDEF"`` 查表，所以进制最大到 16。

书上有两个版本，都在这个文件里：

- ``toStr(n, base)``：递归版（4.2.3 节，代码清单 4-3），靠 Python 的调用栈拼出结果
- ``toStrStack(n, base)``：栈版（4.3 节「栈帧：实现递归」，代码清单 4-4），
  自己用一个 ``data_structures.linear.stack.Stack`` 存数位，再弹出来拼成字符串，
  用来体会调用栈在递归里做了什么

书上的栈版用了一个全局的栈，调用完要自己出栈拼接；这里改成在函数里建栈、
直接返回字符串，接口和递归版一样，方便对照测试。

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》4.5 Converting an Integer to a String in Any Base
  https://runestone.academy/ns/books/published/pythonds/Recursion/ConvertinganIntegertoaStringinAnyBase.html
- 《Python数据结构与算法分析》4.6 Stack Frames: Implementing Recursion
  https://runestone.academy/ns/books/published/pythonds/Recursion/StackFramesImplementingRecursion.html
- 《Hello 算法》没有单独讲；递归和调用栈看 2.2 迭代与递归
  https://www.hello-algo.com/chapter_computational_complexity/iteration_and_recursion/
"""


def toStr(n, base):
    """用递归把非负整数 n 转成 base 进制的字符串。

    :param n: 要转换的整数，不能是负数
    :param base: 进制，2~16
    :return: 字符串，大于 9 的数位用大写字母 A~F
    :raises ValueError: n 是负数，或者 base 不在 2~16 之间时
    """


def toStrStack(n, base):
    """用栈（不用递归）把非负整数 n 转成 base 进制的字符串，结果和 toStr 一样。

    :param n: 要转换的整数，不能是负数
    :param base: 进制，2~16
    :return: 字符串，大于 9 的数位用大写字母 A~F
    :raises ValueError: n 是负数，或者 base 不在 2~16 之间时
    """


def _check(n, base):
    """检查参数，不合法就抛 ValueError。

    :param n: 要转换的整数
    :param base: 进制
    :raises ValueError: n 是负数，或者 base 不在 2~16 之间时
    """
    if n < 0:
        raise ValueError(f"n 不能是负数：{n!r}")
    if not 2 <= base <= 16:
        raise ValueError(f"base 要在 2~16 之间：{base!r}")
