class Solution:
    def longestSubsequence(self, s, k):
        value = length = 0
        for x in reversed(s):
            if x=='0':
                length += 1
            elif value+(1<<length)<=k:
                value += 1<<length
                length += 1
        return length
