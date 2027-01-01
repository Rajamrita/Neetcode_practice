
class Solution:
    def rob(self, nums: list[int]) -> int:

        if len(nums) == 1:
            return nums[0]

        def rob_linear(houses: list[int]) -> int:
            prev2 = 0
            prev1 = 0

            for amount in houses:
                current = max(prev1, prev2 + amount)

                prev2 = prev1
                prev1 = current

            return prev1

        # Case 1: Exclude last house
        # Case 2: Exclude first house
        return max(
            rob_linear(nums[:-1]),
            rob_linear(nums[1:])
        )


# Main program
nums = [2, 3, 2]

result = Solution().rob(nums)

print("Maximum Money:", result)
