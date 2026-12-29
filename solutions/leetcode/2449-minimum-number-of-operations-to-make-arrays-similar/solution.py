class Solution:
    def makeSimilar(self, nums, target):
        def order(x):
            return x%2,x
        a,b = sorted(nums,key=order),sorted(target,key=order)
        return sum(abs(x-y) for x,y in zip(a,b))//4
