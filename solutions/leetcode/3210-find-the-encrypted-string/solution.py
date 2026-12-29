class Solution:
    def getEncryptedString(self, s, k):
        k %= len(s)
        return s[k:]+s[:k]
