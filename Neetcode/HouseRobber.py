
class Solution:
    def rob(self, nums: list[int]) -> int:

        prev2 = 0
        prev1 = 0

        for money in nums:
            curr = max(prev1, prev2 + money)

            prev2, prev1 = prev1, curr

        return prev1


# Main program
nums = [1, 2, 3, 1]

result = Solution().rob(nums)

print("Maximum Money:", result)
