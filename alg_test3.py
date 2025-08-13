# 使用递归的方法来对包含数字的数组进行求和，例如：[1, 3, 5, 7]求和结果应该为16
# 时间复杂度为O(n)

# 递归基线：如果一个数组中只有小于等于1个元素，就停止递归并返回数组中的元素
# 递归步骤：每次递归，将数组中的第一个元素取出，对子数组和进行递归调用并和取出的元素求和
def caculate_sum(array: list) -> int:
    if len(array) <= 1:
        return array[0]
    else:
        return array[0] + caculate_sum(array[1:])
    
# 测试
array1 = [1, 3, 5, 7]
array2 = [7, 6, 5, 4, 3, 2, 1]
print(caculate_sum(array1))
print(caculate_sum(array2))