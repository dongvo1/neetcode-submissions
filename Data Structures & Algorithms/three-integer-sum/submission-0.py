class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        # -4 -1 -1 0 1 2

        ans = []
        for l in range(len(nums)):
            if l > 0 and nums[l] == nums[l-1]:
                continue
            m, r = l+1, len(nums)-1

            while m < r:
                sumi = nums[l] + nums[m] + nums[r]
                if sumi == 0:
                    ans.append([nums[l],nums[m], nums[r]])
                    m += 1
                    while m < len(nums) and nums[m] == nums[m-1]:
                        m += 1
                elif sumi < 0:
                    m += 1
                else:
                    r -= 1
        return ans