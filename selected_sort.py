# 使用选择排序算法，将数组[4, 56, 43, 108, 23, 7, 98, 65, 3, 187]进行从大到小排序
# 选择排序是一种简单的排序算法，它的工作原理是每次从未排序的部分中选择最小（或最大）的元素，将其放到已排序部分
# 选择排序的时间复杂度是O(n^2)，适用于小规模数据

# 在输入的数组中，搜索并返回最大的元素索引
def search_largest(input_arr: list) -> int:
    # 初始化默认最大值指向输入数组中的第一个元素
    largest_item = input_arr[0]
    largest__index = 0
    # 在循环中，找到当前数组中的最大值
    for item_index in range(len(input_arr)):
        if input_arr[item_index] > largest_item:
            largest_item = input_arr[item_index]
            largest__index = item_index
    return largest__index
    
# 选择排序实现，返回排序之后的数组
def selected_sort(input_arr: list) -> list:
    # 初始化一个空数组，用于存放排序之后的元素
    sorted_array = []
    # 循环遍历输入数组，每次将最大元素从数组中弹出并加入排序后的数组，直到输入数组为空
    while input_arr:
        largest_index = search_largest(input_arr)
        sorted_array.append(input_arr.pop(largest_index))
    return sorted_array


# 思考：选择排序的递归实现
# 基线条件：当输入数组中的元素数<=1的时候，结束递归
# 递归步骤：找到当前未排序数组中的最大元素，将其与子数组中的第一个元素交换位置
def selected_sort2(input_arr: list, started_index=0):
    # 结束递归
    if len(input_arr) - started_index <= 1:
        return
    else:
        # 如果数组中的元素大于1，则找到当前子数组中的最大元素
        largest_item = input_arr[started_index]
        largest__index = started_index
        for item_index in range(started_index, len(input_arr)):
            if input_arr[item_index] > largest_item:
                largest_item = input_arr[item_index]
                largest__index = item_index
        # 将找到的最大元素索引与当前子数组的第一个元素交换位置
        input_arr[started_index], input_arr[largest__index] = input_arr[largest__index], input_arr[started_index]
        # 递归并将起始指针+1
        selected_sort2(input_arr, started_index+1)
        


# 测试
unsorted_array = [4, 56, 43, 108, 23, 7, 98, 65, 3, 187]
unsorted_array2 = [4, 56, 43, 108, 23, 7, 98, 65, 3, 187]
sorted_array = selected_sort(unsorted_array)
print(f"迭代排序后的列表：{sorted_array}")
selected_sort2(unsorted_array2)
print(f"递归排序后的列表: {unsorted_array2}")
    
    

    

