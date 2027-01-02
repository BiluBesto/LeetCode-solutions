class Solution:
    def threeConsecutiveOdds(self, arr: list[int]) -> bool:
        consecC = 1 if arr[0]%2 == 1 else 0
        for i in range(1,len(arr)):
            if arr[i]%2==1:
                consecC +=1
            else:
                consecC = 0
            if consecC == 3:
                return True
        return False

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna