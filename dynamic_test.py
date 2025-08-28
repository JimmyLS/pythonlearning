# 动态规划算法主要用来解决在给定约束条件下优化某种指标的问题。
# 它通过将问题分解为更小的子问题（离散子问题）来解决复杂的问题，并存储这些子问题的结果以避免重复计算。
# 每种动态规划解决方案都涉及网格（grid）或表格（table）的使用，这些网格或表格用于存储子问题的结果。
# 通过填充这些网格或表格，可以逐步构建出最终解决方案。

# 用动态规划算法来求最长公共子序列，例如当用户输入错误单词fosh的时候，判断用户真正想输入的单词是fish还是fort，以此来实现自动纠错
# 解决步骤：
# 1. 分解问题为子问题，实现一个二维网格，x轴代表用户输入的单词(fosh)，y轴则代表用于匹配的目标单词(fish, fort)。每个字母对应一行/列
# 2. 初始化第一个单元格的值为0.在循环中逐个对比每行/列的字母，如果匹配，则将单元格中的值+1。
# 3. 循环完成后，最后一个单元格中的值就是最大公共子序列
# 注意，最长公共子序列并不要求匹配字符连续，而求最长公共子串则需要匹配字符连续，因此这两者的算法略有不同。

def longest_common_subsequence(input_str: str, str_to_match: str) -> int:
    # 识别输入字符串和匹配字符串的字符数，用来创建网格
    len_input_str = len(input_str) # 表示列数
    len_str_to_match = len(str_to_match) # 表示行数
    # 初始化网格的所有元素为0
    grid = []
    for item in range(len_str_to_match):
        grid.append([0] * len_input_str)
    # 循环网格中的每一个单元格
    for i in range(len_str_to_match):
        for j in range(len_input_str):
            if str_to_match[i] == input_str[j]:
                # 如果当前单元格位于第一行或第一列，则将当前单元格中的元素值+1。注意：第一行和第一列的最大匹配数最多为1
                if (i == 0 or j == 0):
                    grid[i][j] += 1
                # 单元格的值为左侧相邻元素和上侧相邻元素中的较大者+1
                else:
                    current_max_match_count = max(grid[i][j-1], grid[i-1][j])
                    grid[i][j] = current_max_match_count + 1
            else:
                # 对于第一行的元素（第一个元素除外），元素的值就等于它左侧相邻元素的值
                if (i == 0 and j > 0):
                    grid[i][j] = grid[i][j-1]
                # 对于第一列的元素（第一个元素除外），元素的值就等于它上侧相邻元素的值
                elif (j == 0 and i > 0):
                    grid[i][j] = grid[i-1][j]
                # 其余情况下，该单元格元素的值等于它左侧相邻元素和上侧相邻元素中的较大者
                else:
                    grid[i][j] = max(grid[i][j-1], grid[i-1][j])
    # 返回网格中的最后一个元素，也就是计算得到的最长公共子序列数
    return grid[len_str_to_match-1][len_input_str-1]
    

# 测试
input_str = "ffoish"
match_str = "fish"
result = longest_common_subsequence(input_str, match_str)
print(f"字符串'{input_str}'与'{match_str}'的最长公共子序列是{result}")