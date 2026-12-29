class Solution:
    def diffArray(self, arr, opr):
        d=[0]*(len(arr)+1)
        for l,r,v in opr:
            d[l]+=v
            d[r+1]-=v
        total=0
        for i in range(len(arr)):
            total+=d[i]
            arr[i]+=total
        return arr
