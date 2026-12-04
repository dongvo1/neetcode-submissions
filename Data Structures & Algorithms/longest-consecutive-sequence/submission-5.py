class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        vis = set(nums)
        maxLength = 0
        
        for i in range(len(nums)):
            if nums[i] - 1 not in vis:
                length = 1
                while nums[i] + length in vis:
                    length += 1
                    
                maxLength = max(length, maxLength)
        return maxLength
