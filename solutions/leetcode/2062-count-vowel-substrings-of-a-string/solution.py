class Solution:
    def countVowelSubstrings(self, word):
        last = dict.fromkeys('aeiou', -1)
        bound = -1
        total = 0
        for i, c in enumerate(word):
            if c in last:
                last[c] = i
                total += max(0, min(last.values()) - bound)
            else:
                bound = i
        return total
