class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        cache = dict()
        def dp(c):  
            if c >= len(cost):
                return 0
                
            if c in cache:
                return cache[c]
            
            cache[c] = min(cost[c]+dp(c+1), cost[c]+dp(c+2))
            return cache[c]
            
        return min(dp(0), dp(1))
        