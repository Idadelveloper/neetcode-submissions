class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:

        cache = dict()

        def dp(i, t):
            if abs(t) > sum(nums[i:]) or i > len(nums):
                return 0
            if i == len(nums):
                return 1 if t == 0 else 0
            if (i, t) in cache:
                return cache[(i, t)]

            add = t - nums[i]
            subs = t + nums[i]

            cache[(i, t)] = dp(i+1, add)  + dp(i+1, subs)
            return cache[(i, t)]

        return dp(0, target)
        