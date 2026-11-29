class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # [10,11,12,13,14,15,16,17,18] target = 15
        l, r = 0, len(nums) - 1

        while l <= r:
            m = (l + r) // 2
            if nums[m] > target:
                r = m - 1
            elif nums[m] < target:
                l = m + 1
            else:
                return m
        return -1


        