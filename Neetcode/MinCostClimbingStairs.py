
class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:

        n = len(cost)

        for i in range(n - 3, -1, -1):
            cost[i] += min(cost[i + 1], cost[i + 2])

        return min(cost[0], cost[1])


# Main program
cost = [10, 15, 20]

result = Solution().minCostClimbingStairs(cost)

print("Minimum Cost:", result)
