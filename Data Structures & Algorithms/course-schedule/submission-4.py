class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        graph = {i:[] for i in range(numCourses)}
        visiting = set()


        for course , prereq in prerequisites:
            graph[course].append(prereq)

        def dfs(crs):
            if crs in visiting: return False
            if graph[crs] == []: return True

            visiting.add(crs)

            for pre in graph[crs]:
                if not dfs(pre): return False

            visiting.remove(crs)
            graph[crs] = []
            return True

        
        for c in range(numCourses):
            if not dfs(c): return False
        
        return True

            

