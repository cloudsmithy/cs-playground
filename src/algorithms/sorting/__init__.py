"""排序（对应书上第 5 章「搜索和排序」的排序部分）。

把一组数据按从小到大排好。

都是原地排序，把列表排成升序，不返回值，跟 ``list.sort`` 一样。

O(n²)：

- ``bubble_sort``：冒泡排序 bubbleSort、短冒泡 shortBubbleSort
- ``selection_sort``：选择排序 selectionSort
- ``insertion_sort``：插入排序 insertionSort

介于两者之间：

- ``shell_sort``：希尔排序 shellSort

O(n log n)：

- ``merge_sort``：归并排序 mergeSort
- ``quick_sort``：快速排序 quickSort（平均）
- ``heap_sort``：堆排序 heapSort（《Hello 算法》）

不靠比较、接近 O(n)（《Hello 算法》）：

- ``bucket_sort``：桶排序 bucketSort
- ``counting_sort``：计数排序 countingSort
- ``radix_sort``：基数排序 radixSort

参考（在线版，节号和纸质书不一样）：

- 《Python数据结构与算法分析》5.6 Sorting（5.7～5.12 是各种排序）
  https://runestone.academy/ns/books/published/pythonds/SortSearch/sorting.html
- 《Hello 算法》第 11 章 排序
  https://www.hello-algo.com/chapter_sorting/
"""
