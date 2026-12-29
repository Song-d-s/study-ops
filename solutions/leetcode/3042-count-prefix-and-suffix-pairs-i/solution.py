class Solution:
    def countPrefixSuffixPairs(self, words):
        return sum(b.startswith(a) and b.endswith(a) for i,a in enumerate(words) for b in words[i+1:])
