# 狄克斯特拉算法
# 当要计算有向无环图（权重不为负）的最小权重路线时，可以使用狄克斯特拉算法

# 实现图
graph = {}
graph['乐谱'] = {}
graph['乐谱']['黑胶唱片'] = 5
graph['乐谱']['海报'] = 0
graph['黑胶唱片'] = {}
graph['黑胶唱片']['吉他'] = 15
graph['黑胶唱片']['架子鼓'] = 20
graph['海报'] = {}
graph['海报']['吉他'] = 30
graph['海报']['架子鼓'] = 35
graph['吉他'] = {}
graph['吉他']['钢琴'] = 20
graph['架子鼓'] = {}
graph['架子鼓']['钢琴'] = 10
graph['钢琴'] = {}

# 除了图，还需要实现两个散列表，一个用来存放到所有节点的costs，另一个用来存放所有节点的parents（起点除外）
# 初始化这两个散列表
# 设置无穷大
infinity = float('inf')
costs = {}
# 从起点来看，只能看到它到它的邻居的权重，而看不到其他节点的权重，因此除起点邻居外的所有节点的cost都被初始化为无穷大
costs['黑胶唱片'] = 5
costs['海报'] = 0
costs['吉他'] = infinity
costs['架子鼓'] = infinity
costs['钢琴'] = infinity
# 与costs散列表类似，parents散列表一开始也只能记录起点邻居节点的parents（为起点），其他的节点的parents只能暂时设置为None。
# 最终填充完数据后，可以根据parents表来计算权重最低的路径
parents = {}
parents['黑胶唱片'] = '乐谱'
parents['海报'] = '乐谱'
parents['吉他'] = None
parents['架子鼓'] = None
parents['钢琴'] = None

# 算法实现步骤
# 1. 从起点开始，找出“最便宜”（cost最低）的节点
# 2. 更新该节点到其邻居的costs，如果costs更新了那么也同时更新parents表
# 3. 重复步骤一和步骤二，直到对图中的所有节点都这样做了
# 4. 计算最终结果路径

# 从costs散列表中找到当前costs最低的节点
def get_lowest_cost_node(costs: dict, processed: set) -> str:
    # 将最低cost初始化为无穷大，最低cost节点设置为None
    lowest_cost = float('inf')
    lowest_cost_node = None
    for node in costs:
        if node not in processed and costs[node] < lowest_cost:
            lowest_cost = costs[node]
            lowest_cost_node = node
    return lowest_cost_node


# 初始化已处理节点列表
processed = set()
# 找到当前cost最低的节点
node = get_lowest_cost_node(costs, processed)
# 当node不为空时持续循环
while node:
    # 找到当前cost最低节点的邻居节点
    neighbours = graph[node]
    # 遍历cost最低节点的所有邻居节点(如果邻居节点不为空)，更新costs和parents散列表
    if neighbours:
        for neighbour in neighbours.keys():
            cost = costs[node] + graph[node][neighbour]
            if cost < costs[neighbour]:
                costs[neighbour] = cost
                parents[neighbour] = node
    # 将当前处理过的节点加入已处理节点列表
    processed.add(node)
    node = get_lowest_cost_node(costs, processed)
    
# 根据parents散列表，以及costs散列表的内容，输出最终的结果路径以及对应的总权重
start = '乐谱'
end = '钢琴'
pointer = end
final_path = []
final_path.append(pointer)
while pointer != start:
    pointer = parents[pointer]
    final_path.insert(0, pointer)
print(f"最终找到的最优路径为：{"->".join(final_path)}, 总权重为：{costs[end]}")
        