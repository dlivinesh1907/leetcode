class Solution:
    def findRedundantDirectedConnection(self, edges: list[list[int]]) -> list[int]:
        n = len(edges)
        parent = {}
        first_conflict = None
        second_conflict = None
        
        for u, v in edges:
            if v in parent:
                first_conflict = [parent[v], v]
                second_conflict = [u, v]
            else:
                parent[v] = u
                
        def find(i, roots):
            path = []
            while roots[i] != i:
                path.append(i)
                i = roots[i]
            for node in path:
                roots[node] = i
            return i

        roots = {i: i for i in range(1, n + 1)}
        
        if first_conflict:
            for u, v in edges:
                if [u, v] == second_conflict:
                    continue
                root_u = find(u, roots)
                root_v = find(v, roots)
                if root_u == root_v:
                    return first_conflict
                roots[root_v] = root_u
            return second_conflict
        else:
            for u, v in edges:
                root_u = find(u, roots)
                root_v = find(v, roots)
                if root_u == root_v:
                    return [u, v]
                roots[root_v] = root_u
        return []