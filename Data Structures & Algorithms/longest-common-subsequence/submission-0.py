class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        cache = dict()

        def dp(a, b):
            length = 0
            if a == len(text1) or b == len(text2):
                return 0
            key = (a, b)
            if key in cache:
                return cache[key]
            if text1[a] == text2[b]:
                cache[key] = 1 + dp(a+1, b+1)
                return cache[key]
            cache[key] = max(dp(a+1, b), dp(a, b+1))
            return cache[key]

        return dp(0, 0)
            
            
        