class Solution:
    def countPrefixSuffixPairs(self, words):
        trie = {}
        ans = 0
        for w in words:
            cur = trie
            for key in zip(w,reversed(w)):
                cur = cur.setdefault(key,{})
                ans += cur.get(0,0)
            cur[0] = cur.get(0,0)+1
        return ans
