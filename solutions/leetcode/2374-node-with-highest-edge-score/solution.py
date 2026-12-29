class Solution:
    def edgeScore(self, edges):
        score = [0]*len(edges)
        for i,x in enumerate(edges):
            score[x] += i
        return score.index(max(score))
