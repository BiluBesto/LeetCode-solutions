class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        resP = [[0 for a in range(len(grid[0]))] for b in range(len(grid))]
        print(resP)
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    ct= 4
                    if i>0 and grid[i-1][j]==1:
                        ct-=1
                    if i<len(grid)-1 and grid[i+1][j]==1:
                        ct-=1
                    if j>0 and grid[i][j-1]==1:
                        ct-=1
                    if j<len(grid[0])-1 and grid[i][j+1]==1:
                        ct-=1
                    resP[i][j] = ct
        res = 0
        for i in range(len(resP)):
            res+=sum(resP[i])
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna