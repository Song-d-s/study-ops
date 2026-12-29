class Solution:
    def maxOperations(self, s):
        ones = ans = 0
        for i,c in enumerate(s):
            if c=='1':
                ones += 1
            elif i and s[i-1]=='1':
                ans += ones
        return ans
