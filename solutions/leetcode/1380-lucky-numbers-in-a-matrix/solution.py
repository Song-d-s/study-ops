class Solution:
    def luckyNumbers(self, matrix):
        maxima = set(map(max, zip(*matrix)))
        return [x for x in map(min, matrix) if x in maxima]
