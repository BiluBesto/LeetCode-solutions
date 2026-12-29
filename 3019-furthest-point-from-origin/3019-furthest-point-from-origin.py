class Solution:
    def furthestDistanceFromOrigin(self, moves: str) -> int:
        curc = 0
        rc = 0
        lc = 0
        for i in moves:
            if i == '_':
                curc+=1
            if i == 'R':
                rc+=1
            if i == 'L':
                lc+=1
        if rc>lc:
            return curc + rc - lc
        return curc + lc - rc 

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna