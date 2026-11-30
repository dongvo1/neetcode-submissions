class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        vis = set(nums)
        longest = 0

        for i in nums:
            if i - 1 not in vis:
                length = 1
                while i + length in vis:
                    length += 1
                longest = max(longest, length)
        return longest

        