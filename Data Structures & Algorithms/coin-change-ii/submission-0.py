class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        cache = {}
        def dp(c, a):
            if a == 0:
                return 1
            if c == len(coins):
                return 0

            if (c, a) in cache:
                return cache[(c, a)]
            
            ways = dp(c + 1, a)
            if a - coins[c] >= 0:
                ways += dp(c, a-coins[c])
            cache[(c, a)] = ways
            return ways

        return dp(0, amount)
        