class Solution:
    def isSubstringPresent(self, s):
        pairs = set(zip(s,s[1:]))
        return any((b,a) in pairs for a,b in pairs)
