class Solution:
    def convertTime(self, current: str, correct: str) -> int:
        currenttime = 60*int(current[0:2]) + int(current[3:5])
        targettime = 60*int(correct[0:2]) + int(correct[3:5])
        diff = targettime - currenttime
        return diff//60 + (diff%60)//15 + ((diff%60)%15)//5 + ((diff%60)%15)%5
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna