class Solution:
    def diagonalSum(self, mat: list[list[int]]) -> int:
        res = 0

        for i in range(len(mat)):
            for j in range(len(mat)):
                if i == j or i+j == len(mat) - 1:
                    res+=mat[i][j]
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna