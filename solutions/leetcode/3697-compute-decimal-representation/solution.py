class Solution:
    def decimalRepresentation(self, n):
        result = []
        p = 1
        while n:
            n,d = divmod(n,10)
            if d:
                result.append(d*p)
            p *= 10
        return result[::-1]
