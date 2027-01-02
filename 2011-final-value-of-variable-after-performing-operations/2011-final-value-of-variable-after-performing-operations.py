class Solution:
    def finalValueAfterOperations(self, operations: list[str]) -> int:
        res =0
        for operation in operations:
            if operation == "X++" or operation== "++X":
                res+=1
            if operation == "X--" or operation == "--X":
                res-=1
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna