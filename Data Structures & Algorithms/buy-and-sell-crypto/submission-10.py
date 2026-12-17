class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy, profit = prices[0], 0
        for i in range(1, len(prices)):
            if prices[i] > buy:
                profit = max(prices[i] - buy, profit)
            else:
                buy = prices[i]
        return profit