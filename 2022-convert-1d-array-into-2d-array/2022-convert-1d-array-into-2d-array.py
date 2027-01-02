class Solution:
    def construct2DArray(self, original: list[int], m: int, n: int) -> list[list[int]]:
        if m*n!= len(original):
            return []
        newArr = []
        for i in range(m):
            row = []
            for j in range(n):
                row.append(original.pop(0))
            newArr.append(row)
        return newArr

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna