"""散列表 HashTable：通过散列函数把键直接映射到存储位置的映射（Map）。

每个键经过散列函数算出一个槽位编号，值就存在那个槽位里，
所以查找、插入、删除平均只要 O(1)。两个键算出同一个槽位叫冲突，
书上用开放定址法（线性探测）或链接法解决。就像图书馆按书号直接找到书架，
不用一排一排地找。

映射（Map）抽象数据类型定义的操作：

- ``Map()``：创建一个空映射
- ``put(key, val)``：加入键值对，键已存在就替换旧值，不返回值
- ``get(key)``：返回键对应的值，键不存在返回 None
- ``del amap[key]``：删除键值对
- ``len(amap)``：键值对的数目
- ``key in amap``：是否有这个键，返回布尔值

常见用途：Python 的 dict 和 set、缓存、计数、去重、数据库索引。
"""


class HashTable[K, V]:
    """散列表：用散列函数把键映射到槽位，实现映射 ADT。

    K 是键的类型，V 是值的类型，比如 HashTable[int, str]。
    """

    def __init__(self) -> None:
        """创建一个空散列表。"""

    def put(self, key: K, val: V) -> None:
        """加入一个键值对，键已存在就用新值替换，不返回任何值。

        :param key: 键
        :param val: 值
        """

    def get(self, key: K) -> V | None:
        """返回键对应的值。

        :param key: 要查找的键
        :return: 键对应的值，键不存在返回 None
        """

    def __getitem__(self, key: K) -> V | None:
        """支持 ``table[key]`` 取值，和 ``get`` 一样。

        :param key: 要查找的键
        :return: 键对应的值，键不存在返回 None
        """

    def __setitem__(self, key: K, val: V) -> None:
        """支持 ``table[key] = val`` 赋值，和 ``put`` 一样。

        :param key: 键
        :param val: 值
        """

    def __delitem__(self, key: K) -> None:
        """支持 ``del table[key]`` 删除键值对。

        :param key: 要删除的键
        :raises KeyError: 键不存在时
        """

    def __len__(self) -> int:
        """支持 ``len(table)``，返回键值对的数目。

        :return: 整数，键值对数目
        """

    def __contains__(self, key: object) -> bool:
        """支持 ``key in table``，检查是否有这个键。

        :param key: 要检查的键
        :return: 布尔值，有返回 True，否则返回 False
        """
