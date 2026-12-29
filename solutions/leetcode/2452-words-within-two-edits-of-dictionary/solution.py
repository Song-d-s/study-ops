class Solution:
    def twoEditWords(self, queries, dictionary):
        return [q for q in queries if any(sum(a!=b for a,b in zip(q,w))<=2 for w in dictionary)]
