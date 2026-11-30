class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        def dfs(i: int, path: list) -> None:
            if i == len(nums):
                result.append(path.copy())
                return

            dfs(i + 1, path)
            path.append(nums[i])
            dfs(i + 1, path)
            path.pop()

        dfs(0, [])
        return result



