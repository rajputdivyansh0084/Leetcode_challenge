from collections import deque

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        group_graph = [[] for _ in range(m)]
        item_graph = [[] for _ in range(n)]

        group_indegree = [0] * m
        item_indegree = [0] * n

        for i in range(n):
            for j in beforeItems[i]:
                item_graph[j].append(i)
                item_indegree[i] += 1

                if group[i] != group[j]:
                    group_graph[group[j]].append(group[i])
                    group_indegree[group[i]] += 1

        def topo_sort(graph, indegree):
            q = deque(i for i in range(len(indegree)) if indegree[i] == 0)
            order = []

            while q:
                node = q.popleft()
                order.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1
                    if indegree[nei] == 0:
                        q.append(nei)

            return order if len(order) == len(indegree) else []

        group_order = topo_sort(group_graph, group_indegree)
        item_order = topo_sort(item_graph, item_indegree)

        if not group_order or not item_order:
            return []

        grouped_items = [[] for _ in range(m)]

        for item in item_order:
            grouped_items[group[item]].append(item)

        result = []

        for g in group_order:
            result.extend(grouped_items[g])

        return result