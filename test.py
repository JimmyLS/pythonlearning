# 算法题1 有两个从小到达排列的有序数组，将他们组合成一个新数组同样要按照从小到大排列

def concat_arrays(array1, array2):
    # 定义两个指针，分别指向两个数组的开头
    index1 = 0
    index2 = 0
    # 定义一个空数组用来存放比较后的结果
    final_array = []
    # 在循环中分别比较两个数组中指针指向位置的值，比较后较小的加入最后的结果数组，并且将指针指向下一个数组元素
    while index1 < len(array1) and index2 < len(array2):
        if array1[index1] < array2[index2]:
            final_array.append(array1[index1])
            index1 += 1
        else:
            final_array.append(array2[index2])
            index2 += 1
    # 比较完成以后，将数组中可能剩余的元素（有序的）附加到结果数组的最后
    final_array.extend(array1[index1:])
    final_array.extend(array2[index2:])
    return final_array
    
# 时间复杂度为O(m+n), 空间复杂度也为O(m+n)。m和n为两个数组中的元素数量

# 测试
array1 = [1, 3, 5, 8, 10]
array2 = [1, 2, 6, 9, 11, 15, 19]
result = concat_arrays(array1, array2)
for item in result:
    print(item, end=" ")
    