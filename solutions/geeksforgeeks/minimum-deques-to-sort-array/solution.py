class Solution:
    def minDeques(self, arr):
        order=sorted(range(len(arr)),key=arr.__getitem__)
        return 1+sum(a<b>c for a,b,c in zip(order,order[1:],order[2:]))
