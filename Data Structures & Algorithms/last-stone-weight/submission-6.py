class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)
        while len(stones) > 1:
            x = heapq.heappop_max(stones)
            y = heapq.heappop_max(stones) # Always lighter or same weight of x
            if y < x:
                heapq.heappush_max(stones, x - y)

        return stones[0] if stones else 0


# Time-Complexity: O(N) + N * log(N) -> N * log(N)
# Space-Complexity: O(1)