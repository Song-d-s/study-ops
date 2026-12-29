class Solution:
    def validTrack(self, arr):
        m = len(arr)//2
        d = arr[m+1]-1
        return len(arr)%2 == 1 and d>0 and all(x==1+abs(i-m)*d for i,x in enumerate(arr))
