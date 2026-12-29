class Solution:
    def countOfTeams(self, arr, k):
        total=sum(arr)
        for v in sorted(arr,reverse=True):
            if v*k<=total: break
            total-=v
            k-=1
        return total//k
