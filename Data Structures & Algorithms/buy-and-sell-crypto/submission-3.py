class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low = prices[0]
        maxDiff = 0
        for i in range(1, len(prices)):
            if low >= prices[i]:
                low = prices[i]
            else:
                maxDiff = max(maxDiff, prices[i] - low)
        return maxDiff