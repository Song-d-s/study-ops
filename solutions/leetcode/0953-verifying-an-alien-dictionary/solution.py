class Solution:
    def isAlienSorted(self, words, order):
        rank = {c:i for i,c in enumerate(order)}
        values = [[rank[c] for c in word] for word in words]
        return all(a <= b for a,b in zip(values, values[1:]))
