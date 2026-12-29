class Solution:
    def findMinValue(self, arr):
        from math import exp, log, fsum, prod
        n = len(arr)
        y = exp(fsum(map(log, arr))/n)
        m = round(y)
        if abs(y-m)>0.0001: return int(y)+1
        if min(arr)==max(arr): return arr[0]+1
        a = arr
        while len(a)>1: a = [prod(a[i:i+2]) for i in range(0,len(a),2)]
        return m + (m**n <= a[0])
