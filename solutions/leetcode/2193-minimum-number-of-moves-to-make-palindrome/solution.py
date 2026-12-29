class Solution:
    def minMovesToMakePalindrome(self, s):
        ans = 0
        while s:
            i = s.index(s[-1])
            if i==len(s)-1:
                ans += i//2
                s = s[:-1]
            else:
                ans += i
                s = s[:i]+s[i+1:-1]
        return ans
