class Solution:
    def mostFreqEle(self, arr):
        from collections import Counter
        f=Counter(arr)
        return max(f,key=lambda x:(f[x],x))
