class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        n = len(prices)
        lowestBuy = prices[0]

        for i in range(n):
            if prices[i] < lowestBuy:
                lowestBuy = prices[i]
            profit = prices[i] - lowestBuy
            maxProfit = max(maxProfit, profit) 
        return maxProfit

        