class Solution:
    def findThePrefixCommonArray(self, A, B):
        seen = set()
        ans = []
        for i,(a,b) in enumerate(zip(A,B),1):
            seen.update((a,b))
            ans.append(2*i-len(seen))
        return ans
