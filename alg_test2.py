# 算法题2 有一个字符串例如abcdefabc，需要获取最大不重复字符串的长度

def get_len_of_longest_substring(input_string: str) -> int:
    # 使用滑动窗口来解决该问题
    # 设置左右两个指针和一个字典
    # 字典的key用来存储字符，value用来存储字符在输入字符串中所对应的索引
    char_dict = {}
    left = 0
    right = 0
    # 初始化最大不重复字符串长度为0
    max_len = 0
    # 在循环中移动右指针
    for right in range(len(input_string)):
        # 如果右指针当前指向位置的字符在字典中，那么找到该字符在字典中的值也即索引，将左指针指向该索引+1的位置
        if input_string[right] in char_dict:
            dup_char_index = char_dict[input_string[right]]
            left = dup_char_index + 1
            # 如果更新后的左指针索引等于当前右指针索引，那么清空字典中的所有数据
            if left == right:
                char_dict.clear()
        # 将右指针所指向的字符添加和它所对应的索引添加到字典中
        char_dict[input_string[right]] = right
        # 更新最大不重复字符串长度，值为当前max_len和滑动窗口中的较大者
        max_len = max(max_len, right - left + 1)
    # 返回最后得到的max_len值
    return max_len

# 测试
test_string1 = "abcdefabc"
test_string2 = "bbbbbbb"
test_string3 = "abcabcabcdeabc"
test_string4 = "abcdefgaabcsdgxyz"
result1 = get_len_of_longest_substring(test_string1)
result2 = get_len_of_longest_substring(test_string2)
result3 = get_len_of_longest_substring(test_string3)
result4 = get_len_of_longest_substring(test_string4)
print(f"Result1: {result1}, Result2: {result2}, Result3: {result3}, Result4: {result4}")


            