class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        cmpMap = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            cmpMap[crs].append(pre)

        visited = set()

        def dfs(crs):
            if crs in visited:
                return False
            if cmpMap[crs] == []:
                return True

            visited.add(crs)
            for pre in cmpMap[crs]:
                if not dfs(pre):
                    return False
            visited.remove(crs)
            cmpMap[crs] = []
            return True

        for crs in range(numCourses):
            if not dfs(crs):
                return False
        return True
