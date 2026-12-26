class Solution:
    def reverseSubmatrix(self, grid: List[List[int]], x: int, y: int, k: int) -> List[List[int]]:
        rows = len(grid)
        cols = len(grid[0])
        for i in range(x,x+k//2):
            for j in range(y,y+k):
                temp = grid[i][j]
                grid[i][j] = grid[x+k-(i-x)-1][j]
                grid[x+k-(i-x)-1][j] = temp
        return grid


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna