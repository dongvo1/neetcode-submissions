class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        vis = set(nums)
        maxLongest = 0

        for i in range(len(nums)):
            if nums[i] - 1 not in vis:
                long = 0
                while nums[i] + long in vis:
                    long += 1
                
                maxLongest = max(long, maxLongest)
            
        return maxLongest


        