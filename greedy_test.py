# 贪婪算法可以用来解决NP完全问题中的某些特例，在这种情况下，贪婪算法能够找到最优解（可能并非最准确的答案，但也足够优秀）。

# states_needed集合代表所有的州，stations散列表代表可供选择的广播台清单，其中value代表该广播台所覆盖的州
# 求在所有广播台中，选出覆盖所有州的最小集合
states_needed = set(['mt', 'wa', 'or', 'id', 'nv', 'ut', 'ca', 'az'])
stations = {}
stations["kone"] = set(['id', 'nv', 'ut'])
stations["ktwo"] = set(['wa', 'id', 'mt'])
stations["kthree"] = set(['or', 'nv', 'ca'])
stations["kfour"] = set(['nv', 'ut'])
stations["kfive"] = set(['ca', 'az'])

# 求解步骤：
# 1. 找出一个广播台，它覆盖了最多的未覆盖州
# 2. 重复第一步，直到覆盖了所有的州
# final_stations集合代表找到的广播台
final_stations = set()
# 初始化已处理的州集合
covered_states = set()
# 如果还没有覆盖完所有州，就不断循环
while (states_needed - covered_states):
    # 初始化单次找出的最优广播台
    best_station = None
    # 初始化覆盖最多州的数量
    most_covered_states_num = 0
    for station, states in stations.items():
        # 求两个集合的交集，找出当前覆盖最多未覆盖州的广播台
        uncovered_states = states_needed - covered_states
        covered_states_num = len(states & uncovered_states)
        # 只有当当前广播台覆盖的未覆盖州数量大于之前找到的最大值，且该广播台不在最终集合中时，才更新最优广播台
        if (station not in final_stations and most_covered_states_num < covered_states_num):
            most_covered_states_num = covered_states_num
            covered_states = covered_states | (states & uncovered_states)
            best_station = station
    final_stations.add(best_station)

# 测试
print(f"最终找到的最小广播台集合为：{final_stations}")

# 时间复杂度为O(n^2)，空间复杂度为O(n)