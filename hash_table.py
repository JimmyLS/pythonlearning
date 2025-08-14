# 实现散列函数
# 散列函数的平均时间复杂度为O(1)，可以在大量数据中快速查找数据
# 参考自https://www.w3schools.com/python/python_dsa_hashtables.asp

my_list = [None, None, None, None, None, None, None, None, None, None]

# 散列函数：将字符串转换为整数
# 这里使用简单的字符求和方法，将字符串中的每个字符的ASCII值相加，然后对散列表的大小取模
# 例如，字符串"abc"的散列值为 (97 + 98 + 99) % 10 = 4
def hash_function(value):
  sum_of_chars = 0
  for char in value:
    sum_of_chars += ord(char)

  return sum_of_chars % 10

# 将字符串添加到散列表中
# 这里假设散列表的大小为10
# 如果发生冲突（即散列值相同），则直接覆盖原有值
# 注意：在实际应用中，应该使用更复杂的冲突解决方法，如链地址法或开放寻址法
def add(name):
  index = hash_function(name)
  my_list[index] = name

# 检查散列表中是否包含某个字符串
# 这里直接检查散列表中对应索引的值是否与要查找的字符串相同
# 注意：这种方法在发生冲突时可能会导致错误的结果
# 在实际应用中，应该使用更复杂的查找方法
def contains(name):
  index = hash_function(name)
  return my_list[index] == name

# 测试散列函数
add('Alice')
add('Bob')
add('Pete')
add('Jones')
add('Lisa')
add('Siri')
print(my_list)
print("'Pete' is in the Hash Table:", contains('Pete'))