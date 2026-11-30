class Solution:
    def isPalindrome(self, s: str) -> bool:
        # left and right pointer
        # if left != right return false

        reals = ""

        for i in s:
            if i.isalnum():
                reals += i.lower()
        print(reals)
        l, r = 0 , len(reals) - 1
        while l <= r:
            if reals[l] != reals[r]:
                return False
            l += 1
            r -= 1

        return True
        