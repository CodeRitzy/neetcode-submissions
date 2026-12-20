class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        mini = prices[0]
        for p in prices:
            if p < mini:
                mini = p
            if p - mini > profit: 
                profit = p - mini
        return profit
