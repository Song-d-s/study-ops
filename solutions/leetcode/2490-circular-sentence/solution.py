class Solution:
    def isCircularSentence(self, sentence):
        words = sentence.split()
        return all(word[0] == words[i-1][-1] for i,word in enumerate(words))
