class Solution:
    def isSumEqual(self, firstWord, secondWord, targetWord):
        def value(word):
            return int(''.join(str(ord(x)-97) for x in word))
        return value(firstWord) + value(secondWord) == value(targetWord)
