class Solution:
    def isPrefixOfWord(self, sentence, searchWord):
        for i, word in enumerate(sentence.split(), 1):
            if word.startswith(searchWord):
                return i
        return -1
