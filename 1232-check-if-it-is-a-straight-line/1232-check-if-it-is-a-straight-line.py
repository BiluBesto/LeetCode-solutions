class Solution:
    def checkStraightLine(self, coordinates: list[list[int]]) -> bool:
        slopecal = (coordinates[1][1]  - coordinates[0][1] )/(coordinates[1][0] - coordinates[0][0]) if (coordinates[1][0] - coordinates[0][0])!=0 else float('inf')
        for i in range(2,len(coordinates)):
            newslope = (coordinates[i][1]  - coordinates[i-1][1] )/(coordinates[i][0] - coordinates[i-1][0]) if (coordinates[i][0] - coordinates[i-1][0])!=0 else float('inf')
            if newslope!=slopecal:
                return False
        return True

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna