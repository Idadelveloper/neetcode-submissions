class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        visited = set()
        count = 0
        COLS = len(grid[0])
        ROWS = len(grid)

        def dfs(r, c):

            if r == ROWS or c == COLS or r < 0 or c < 0:
                return

            key = (r, c) 
            if key in visited:
                return

            visited.add(key)
            if grid[r][c] == "0":
                return

            if c+1 < COLS:
                dfs(r, c+1)
            if r+1 < ROWS:
                dfs(r+1, c)
            if r-1 >= 0:
                dfs(r-1, c)
            if c-1 >= 0:  
                dfs(r, c-1)

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == "1" and (i, j) not in visited:
                    dfs(i, j)
                    count += 1

        return count

            
        