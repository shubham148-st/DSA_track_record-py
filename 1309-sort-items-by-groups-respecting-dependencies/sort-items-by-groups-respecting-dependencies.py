class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        next_group = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group
                next_group += 1
        total_groups = next_group

        item_adj: list[list[int]] = [[] for _ in range(n)]
        item_indegree = [0] * n

        group_adj: list[set[int]] = [set() for _ in range(total_groups)]
        group_indegree = [0] * total_groups

        for i in range(n):
            gi = group[i]
            for prev in beforeItems[i]:
                item_adj[prev].append(i)
                item_indegree[i] += 1

                gp = group[prev]
                if gp != gi and gi not in group_adj[gp]:
                    group_adj[gp].add(gi)
                    group_indegree[gi] += 1

        def topo_sort(num_nodes: int, adj, indegree: list[int]) -> list[int]:
            q = deque(i for i in range(num_nodes) if indegree[i] == 0)
            order: list[int] = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in adj[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        q.append(v)
            return order if len(order) == num_nodes else []

        group_order = topo_sort(total_groups, group_adj, group_indegree)
        if not group_order:
            return []

        item_order = topo_sort(n, item_adj, item_indegree)
        if not item_order:
            return []

        grouped_items: list[list[int]] = [[] for _ in range(total_groups)]
        for item in item_order:
            grouped_items[group[item]].append(item)

        ans: list[int] = []
        for g in group_order:
            ans.extend(grouped_items[g])

        return ans