class Solution:
    def missingNumber(self, nums: List[int]) -> int:

        return sum(range(len(nums) + 1)) - sum(nums)

        # add everything from [0,n] - sum of current array.
        