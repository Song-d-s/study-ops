class Solution:
    def sameProduct(self, arr):
        seen = set()
        for i,x in enumerate(arr):
            for j in range(i):
                p = x*arr[j]
                if p in seen:
                    return True
                seen.add(p)
        return False
