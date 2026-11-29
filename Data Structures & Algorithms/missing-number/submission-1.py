class Solution:
    def missingNumber(self, nums: List[int]) -> int:

        # [0,1,3]
        res = len(nums)  # 3

        for i in range(len(nums)):
            res += i - nums[i]
            print(res)
            # 3 + 0 - 0
            # 3 + 1 - 1
            # 3 + 2 - 3
        return res



        # add everything from [0,n] - sum of current array.
        