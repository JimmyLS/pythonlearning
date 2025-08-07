# 使用二分法进行查找，例如在1-100中查找一个数

def binary_search(array: list, item: int) -> int:
    # 设置高低两个指针，用户跟踪搜索范围
     low = 0
     high = len(array) - 1
    #  只要低指针不超过高指针，就继续查找
     while low <= high:
        #  计算中间位置
         mid = (low + high) // 2
         guess = array[mid]
        #  如果猜测的数小于目标数，调整低指针
         if guess < item:
             low = mid + 1
        #  找到了元素
         elif guess == item:
             return mid
        #  如果猜测的数大于目标数，调整高指针
         else:
             high = mid - 1
    # 如果没有找到，返回None
     return None
 
 
#  测试
test_array = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
item = 4
result = binary_search(test_array, item)
if result is not None:
    print(f"元素 {item} 在数组中的索引位置是: {result}")