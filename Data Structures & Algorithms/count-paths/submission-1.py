class Solution:
    def uniquePaths(self, m: int, n: int) -> int:

        xf, yf = m-1, n-1
        cache = dict()

        def dfs(x, y):
            if x > xf or y > yf:
                return 0
            if x == xf and y == yf:
                return 1

            key = (x, y)
            if key in cache:
                return cache[key]
            cache[key] = dfs(x+1, y) + dfs(x, y+1)
            return cache[key]

        return dfs(0, 0)

        