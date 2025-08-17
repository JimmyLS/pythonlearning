# 广度优先算法
# 例子：从你的朋友中开始，逐层向外扩展，直到找到目标（芒果销售商， 假设以字母m结尾的人就是芒果销售商）

# 导入队列
from collections import deque

# 从图的起点（you）开始查找
# 将与当前起点的邻居加入队列，从队列中弹出并查找其中的每个元素
# 如果成功，就输出找到了芒果销售商
# 如果失败，就将该点的邻居加入队列末尾
# 循环执行，直到找到元素或者队列为空（没找到元素）
# 同时需要维系一个列表，用来保存所有已经检查过的元素，以确保相同元素不被重复检查
def breath_first_search(graph: dict, name: str):
    # 定义队列
    search_queue = deque()
    search_queue += graph[name]
    processed_list = []
    while search_queue:
        item = search_queue.popleft()
        if item not in processed_list:
            if item[-1] == 'm':
                print(f"找到了芒果销售商！他/她是：{item}")
                return
            else:
                search_queue += graph.get(item, [])
                processed_list.append(item)
    print("没有找到芒果销售商。")
    

# 测试
# 用散列表实现图
graph = {}
# 你的直接朋友
graph['you'] = ['alice', 'bob', 'claire']
# 朋友的朋友
graph['alice'] = ['peggy']
graph['bob'] = ['anuj', 'peggy']
graph['claire'] = ['thom', 'jonny']
breath_first_search(graph, 'you')
        
    
    



