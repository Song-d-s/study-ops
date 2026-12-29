class Solution:
    def sumSubarrayMins(self,arr):
        stack=[-1]
        total=0
        for i,x in enumerate(arr+[0]):
            while stack[-1]>=0 and arr[stack[-1]]>=x:
                j=stack.pop()
                total+=arr[j]*(i-j)*(j-stack[-1])
            stack.append(i)
        return total%1000000007
