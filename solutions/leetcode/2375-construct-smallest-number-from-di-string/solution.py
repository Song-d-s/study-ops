class Solution:
    def smallestNumber(self, pattern):
        stack = []
        ans = []
        for i,x in enumerate(pattern+'I',1):
            stack.append(str(i))
            if x=='I':
                ans.extend(reversed(stack))
                stack.clear()
        return ''.join(ans)
