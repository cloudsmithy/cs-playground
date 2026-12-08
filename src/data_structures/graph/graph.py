"""图 Graph：由顶点和连接顶点的边组成的结构。

顶点（Vertex）表示事物，边（Edge）表示它们之间的关系，边可以有方向，
也可以带权重（比如距离、费用）。书上用邻接表实现：每个顶点记录自己连向哪些顶点，
以及每条边的权重。就像地图，城市是顶点，城市之间的公路是边，路程是权重。

图的抽象数据类型定义的操作：

- ``Graph()``：创建一个空图
- ``addVertex(key)``：加入一个顶点
- ``addEdge(fromVert, toVert)``：加入一条从 fromVert 到 toVert 的有向边
- ``addEdge(fromVert, toVert, weight)``：加入一条带权重的有向边
- ``getVertex(vertKey)``：按键找到顶点，没有返回 None
- ``getVertices()``：返回所有顶点的键
- ``vertKey in graph``：图里是否有这个顶点，返回布尔值

常见算法：广度优先搜索（BFS）、深度优先搜索（DFS）、拓扑排序、
Dijkstra 最短路径、Prim 最小生成树。

常见用途：地图导航、社交关系、网页链接、任务依赖、网络路由。

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》7.3 The Graph Abstract Data Type
  https://runestone.academy/ns/books/published/pythonds/Graphs/TheGraphAbstractDataType.html
- 《Python数据结构与算法分析》7.5 An Adjacency List
  https://runestone.academy/ns/books/published/pythonds/Graphs/AnAdjacencyList.html
- 《Python数据结构与算法分析》7.6 Implementation
  https://runestone.academy/ns/books/published/pythonds/Graphs/Implementation.html
- 《Hello 算法》9.1 图
  https://www.hello-algo.com/chapter_graph/graph/
- 《Hello 算法》9.2 图基础操作
  https://www.hello-algo.com/chapter_graph/graph_operations/
"""


class Vertex:
    """图中的一个顶点：记录自己的键，以及连向哪些邻居、每条边的权重。"""

    def __init__(self, key):
        """创建一个没有邻居的顶点。

        :param key: 顶点的键
        """

    def addNeighbor(self, nbr, weight=0):
        """加入一条从本顶点到 nbr 的边，不返回任何值。

        :param nbr: 邻居顶点
        :param weight: 边的权重，默认 0
        """

    def getConnections(self):
        """返回本顶点连向的所有邻居顶点。

        :return: 邻居顶点的列表
        """

    def getId(self):
        """返回本顶点的键。

        :return: 顶点的键
        """

    def getWeight(self, nbr):
        """返回从本顶点到 nbr 的边的权重。

        :param nbr: 邻居顶点
        :return: 边的权重
        :raises KeyError: nbr 不是本顶点的邻居时
        """


class Graph:
    """有向图：用邻接表保存所有顶点和边。"""

    def __init__(self):
        """创建一个空图。"""

    def addVertex(self, key):
        """加入一个顶点。

        :param key: 顶点的键
        :return: 新建的顶点
        """

    def getVertex(self, vertKey):
        """按键找到顶点。

        :param vertKey: 顶点的键
        :return: 对应的顶点，没有返回 None
        """

    def addEdge(self, fromVert, toVert, weight=0):
        """加入一条从 fromVert 到 toVert 的有向边，顶点不存在时会先加入，不返回任何值。

        :param fromVert: 起点的键
        :param toVert: 终点的键
        :param weight: 边的权重，默认 0
        """

    def getVertices(self):
        """返回图中所有顶点的键。

        :return: 顶点键的列表
        """

    def __contains__(self, vertKey):
        """支持 ``vertKey in graph``，检查图里是否有这个顶点。

        :param vertKey: 顶点的键
        :return: 布尔值，有返回 True，否则返回 False
        """
