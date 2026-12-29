class Solution:
    def sumOfMax(self, arr):
        stack = []
        ans = cur = 0
        for x in arr:
            count = 1
            while stack and stack[-1][0]<=x:
                y,n = stack.pop()
                cur -= y*n
                count += n
            cur += x*count
            ans += cur
            stack.append((x,count))
        return ans
