class Solution:
    def getSmallestString(self, s):
        for i in range(len(s)-1):
            a,b = s[i:i+2]
            if a>b and ord(a)%2 == ord(b)%2:
                return s[:i]+b+a+s[i+2:]
        return s
