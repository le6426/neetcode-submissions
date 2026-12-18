class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0

        for pos, val in enumerate(prices):
            for pos1, val1 in enumerate(prices[pos:]):
                res = max(val1 - val, res)

        return res