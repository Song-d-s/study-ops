class Solution:
    def groupShiftedString(self, arr):
        groups = {}
        for word in arr:
            key = tuple((ord(c)-ord(word[0]))%26 for c in word)
            groups.setdefault(key,[]).append(word)
        return list(groups.values())
