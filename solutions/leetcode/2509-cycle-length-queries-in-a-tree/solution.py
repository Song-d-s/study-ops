class Solution:
    def cycleLengthQueries(self, n, queries):
        ans = []
        for a,b in queries:
            length = 1
            while a!=b:
                if a>b:
                    a //= 2
                else:
                    b //= 2
                length += 1
            ans.append(length)
        return ans
