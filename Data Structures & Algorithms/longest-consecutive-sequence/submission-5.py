class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        visited = set()
        longest = 0

        for n in nums:
            if n in visited:
                continue
            if n-1 not in numSet:
                length = 0
                while n+length in numSet:
                    visited.add(n+length)
                    length += 1
                longest = max(length, longest)

        return longest

        