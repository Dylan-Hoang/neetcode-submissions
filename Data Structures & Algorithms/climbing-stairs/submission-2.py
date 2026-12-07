class Solution:
    def climbStairs(self, n: int) -> int:
        cache = {}
        cache[1] = 1
        cache[2] = 2
        def dfs(n):
            if n not in cache:
                cache[n] = dfs(n-2) + dfs(n-1)
                return cache[n]
            else:
                return cache[n]
        return dfs(n)
        