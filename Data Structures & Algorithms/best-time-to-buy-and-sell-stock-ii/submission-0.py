class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i = 0
        profit = 0
        for j in range(len(prices)):
            if prices[j] > prices[i]:
                profit += (prices[j] - prices[i])
                i = j
            else:
                i = j
        return profit