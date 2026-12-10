class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = {c: [] for c in range(numCourses)}
       
        visited , cycle = set(), set()
        result = []

        for crs, pre in prerequisites:
            graph[crs].append(pre)

        def dfs(crs):
            if crs in cycle: return False
            if crs in visited: return True
            cycle.add(crs)
            for c in graph[crs]:
                if not dfs(c): return False
            cycle.remove(crs)
            visited.add(crs)
            result.append(crs)
            return True
        
        for crs in graph:
            if not dfs(crs): return []
        
        return result
