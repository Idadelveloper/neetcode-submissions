class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        cache = dict()

        def dp(i, buying):
            if i >= len(prices):
                return 0

            key = (i, buying)
            if key in cache:
                return cache[key]

            skip = dp(i + 1, buying)
            
            if buying:
                action = dp(i + 1, False) - prices[i]
            else:
                action = dp(i + 2, True) + prices[i]
            cache[key] = max(skip, action)

            return cache[key]

        return dp(0, True)

            

            
        