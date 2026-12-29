class Solution:
    def minValidStrings(self, words, target):
        trie = {}
        for word in words:
            node = trie
            for c in word:
                node = node.setdefault(c,{})
        end = far = steps = 0
        for i in range(len(target)):
            node = trie
            j = i
            while j<len(target) and target[j] in node:
                node = node[target[j]]
                j += 1
            far = max(far,j)
            if i==end:
                if far==i:
                    return -1
                steps += 1
                end = far
                if end==len(target):
                    return steps
        return -1
