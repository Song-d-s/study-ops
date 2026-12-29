class Solution:
    def sumPrefixScores(self, words):
        trie = {}
        for word in words:
            node = trie
            for c in word:
                node = node.setdefault(c,{})
                node[0] = node.get(0,0)+1
        ans = []
        for word in words:
            node = trie
            score = 0
            for c in word:
                node = node[c]
                score += node[0]
            ans.append(score)
        return ans
