class Solution:
    def rob(self, nums: List[int]) -> int:
        cache = [None] * len(nums)
        def dfs(i: int):
            if i >= len(nums):
                return 0
            if cache[i] is not None:
                return cache[i]

            take = nums[i] + dfs(i + 2)
            skip = dfs(i + 1)
            cache[i] = max(take, skip)
            return cache[i]

        return max(dfs(0), dfs(1))











            #         (1)
            # (1)             (3)