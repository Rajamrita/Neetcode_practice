
from typing import List

class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        res = 0

        for num in nums:
            res ^= num

        return res


# Main program
nums = [4, 1, 2, 1, 2]

obj = Solution()
print(obj.singleNumber(nums))
