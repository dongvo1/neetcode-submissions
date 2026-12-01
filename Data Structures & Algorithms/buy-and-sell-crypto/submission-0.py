class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        maxProfit = 0
        
        for r in range(1, len(prices)):
            if prices[r] > prices[l]:
                maxProfit = max(prices[r] - prices[l], maxProfit)
            else:
                l = r
        
        return maxProfit
