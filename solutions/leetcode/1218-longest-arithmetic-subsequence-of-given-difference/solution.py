class Solution:
    def longestSubsequence(self,arr,difference):
        d={}
        for x in arr: d[x]=d.get(x-difference,0)+1
        return max(d.values())
