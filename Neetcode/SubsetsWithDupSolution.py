
class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        res: list[list[int]] = []

        def backtrack(start: int, path: list[int]) -> None:
            res.append(path[:])

            for i in range(start, len(nums)):
                if i > start and nums[i] == nums[i - 1]:
                    continue

                path.append(nums[i])
                backtrack(i + 1, path)
                path.pop()

        backtrack(0, [])
        return res


# Main program
nums = [1, 2, 2]

obj = Solution()
print("All unique subsets:", obj.subsetsWithDup(nums))
