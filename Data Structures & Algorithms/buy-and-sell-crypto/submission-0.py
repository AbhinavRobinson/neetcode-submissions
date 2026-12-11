class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        b,s = 0,1
        mx = 0
        while s < len(prices):
            if prices[b] < prices[s]:
                mx = max(mx, prices[s]-prices[b])
            else:
                b = s
            s += 1
        return mx