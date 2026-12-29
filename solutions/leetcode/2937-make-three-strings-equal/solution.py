class Solution:
    def findMinimumOperations(self, s1, s2, s3):
        prefix = 0
        for a,b,c in zip(s1,s2,s3):
            if not a == b == c:
                break
            prefix += 1
        return len(s1)+len(s2)+len(s3)-3*prefix if prefix else -1
