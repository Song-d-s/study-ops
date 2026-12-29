class Solution:
    def lexSmallest(self, s):
        return min(min(s[:i][::-1]+s[i:],s[:-i]+s[-i:][::-1]) for i in range(1,len(s)+1))
