class Solution:
    def splitWordsBySeparator(self, words, separator):
        return [part for w in words for part in w.split(separator) if part]
