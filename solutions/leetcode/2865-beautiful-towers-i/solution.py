class Solution:
    def maximumSumOfHeights(self, maxHeights):
        def sums(heights):
            stack = []
            result = []
            total = 0
            for h in heights:
                count = 1
                while stack and stack[-1][0]>h:
                    old,n = stack.pop()
                    total -= old*n
                    count += n
                stack.append((h,count))
                total += h*count
                result.append(total)
            return result
        left = sums(maxHeights)
        right = sums(maxHeights[::-1])[::-1]
        return max(a+b-h for a,b,h in zip(left,right,maxHeights))
