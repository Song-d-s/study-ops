class Solution:
    def areSimilar(self, mat, k):
        k %= len(mat[0])
        return all(r == r[k:] + r[:k] for r in mat)
