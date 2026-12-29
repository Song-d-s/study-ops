class Solution:
    def validSubstringCount(self, word1, word2):
        from collections import Counter
        need = Counter(word2)
        left = ans = 0
        missing = len(word2)
        for c in word1:
            missing -= need[c]>0
            need[c] -= 1
            while not missing:
                x = word1[left]
                left += 1
                need[x] += 1
                missing += need[x]>0
            ans += left
        return ans
