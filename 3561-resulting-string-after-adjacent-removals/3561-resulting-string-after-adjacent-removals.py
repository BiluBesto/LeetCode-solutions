
class Solution:
    def resultingString(self, s: str) -> str:
        #atleast two consecutive characters - apply condition
        stk = []
        for i in s:
            stk.append(i)
            if len(stk)>=2:
                if (ord(stk[len(stk)-1]) == (ord(stk[len(stk)-2])+1)) or (ord(stk[len(stk)-2]) == (ord(stk[len(stk)-1])+1)) or (stk[len(stk)-1] == 'a' and stk[len(stk)-2] == 'z') or (stk[len(stk)-1]=='z' and stk[len(stk)-2]=='a'):
                    stk.pop(len(stk)-1)
                    stk.pop(len(stk)-1)
        n = "".join(stk)
        return n

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna