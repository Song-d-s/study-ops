class Solution:
    def getLongestSubsequence(self, words, groups):
        return [w for i,w in enumerate(words) if i == 0 or groups[i]!=groups[i-1]]
