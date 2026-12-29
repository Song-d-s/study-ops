class Solution:
    def countPalindromicSubsequence(self,s):
        return sum(len(set(s[s.find(x)+1:s.rfind(x)])) for x in set(s))
