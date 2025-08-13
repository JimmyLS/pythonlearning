# 用D&C算法（基于递归来解决问题）实现快速排序。例如对数组[33, 10, 15, 7, 45]从小到大进行排序
# 快速排序方法比选择排序更高效，其时间复杂度是O(n * log n)，相比之下选择排序为O(n^2)

# 递归基线：当数组中的元素数量小于等于1的时候，停止递归
# 递归步骤：
# 1. 选择一个数组元素作为基准值（这里使用数组的第一个元素）
# 2. 遍历数组中的每一个元素并与基准值比较，将所有小于或等于基准值的元素放在左边的子数组中，将所有大于基准值的元素放在右边的子数组中
# 3. 对基准值左右的子数组进行递归，每次递归将减少子数组中的元素数量，直到达到递归基线
def quick_sort(array: list) -> list:
    if len(array) < 2:
        return array
    else:
        # 定义并初始化基准值
        pivot = array[0]
        # left_sub_array = []
        # right_sub_array = []
        # for index in range(1, len(array)):
        #     if array[index] < pivot:
        #         left_sub_array.append(array[index])
        #     else:
        #         right_sub_array.append(array[index])
        # return quick_sort(left_sub_array) + [pivot] + quick_sort(right_sub_array)
        # 更简洁的表达方式
        less = [i for i in array[1:] if i <= pivot]
        greater = [i for i in array[1:] if i > pivot]
        return less + [pivot] + greater
    
    
# 测试
unsorted_array = [33, 10, 15, 7, 45]
sorted_array = quick_sort(unsorted_array)
print(f"快速排序后的列表: {sorted_array}") 
        
        