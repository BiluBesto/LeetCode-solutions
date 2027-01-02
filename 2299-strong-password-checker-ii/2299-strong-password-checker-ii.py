class Solution:
    def strongPasswordCheckerII(self, password: str) -> bool:
        if len(password)<8:
            return False
        prev = password[0]
        specCount = 0
        digitCount = 0
        upCount = 0
        lowCount = 0
        if prev in "!@#$%^&*()-+":
            specCount = 1
        if prev in "0123456789":
            digitCount = 1
        if prev in "abcdefghijklmnopqrstuvwxyz":
            lowCount = 1
        if prev in "abcdefghijklmnopqrstuvwxyz".upper():
            upCount = 1
        
        for i in range(1,len(password)):
            if password[i] in "!@#$%^&*()-+":
                specCount = 1
                if prev == password[i]:
                    return False
                prev = password[i]
                continue
            if password[i] in "0123456789":
                digitCount = 1
                if prev == password[i]:
                    return False
                prev = password[i]
                continue
            if password[i] in "abcdefghijklmnopqrstuvwxyz":
                lowCount = 1
                if prev == password[i]:
                    return False
                prev = password[i]
                continue
            if password[i] in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
                upCount = 1
                if prev == password[i]:
                    return False
                prev = password[i]
                continue
        return True if upCount&lowCount&digitCount&specCount==1 else False

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna