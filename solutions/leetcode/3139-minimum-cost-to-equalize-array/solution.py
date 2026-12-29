class Solution:
    def minCostToEqualizeArray(self, nums, cost1, cost2):
        n = len(nums)
        s,a,b = sum(nums),min(nums),max(nums)
        m = 1000000007
        if n<3 or cost2>=2*cost1:
            return (n*b-s)*cost1%m
        def price(x):
            total = x*n-s
            pairs = min(total//2,total-(x-a))
            return pairs*cost2+(total-2*pairs)*cost1
        pivot = max(b,(s-2*a)//(n-2))
        return min(price(b),price(pivot),price(pivot+1),price(pivot+2))%m
