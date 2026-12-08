class Solution:
    def rob(self, nums: List[int]) -> int:
        cache = {}
        def dfs(i):
            if i >= len(nums):
                return 0
            if i in cache:
                return cache[i]
            take = nums[i] + dfs(i+2)
            wait = dfs(i+1)
            cache[i] = max(take,wait)
            return cache[i]
        return dfs(0)
            
        