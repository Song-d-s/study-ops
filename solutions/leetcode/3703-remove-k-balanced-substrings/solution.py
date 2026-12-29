class Solution:
    def removeSubstring(self, s, k):
        stack = []
        for c in s:
            if stack and stack[-1][0]==c:
                stack[-1][1] += 1
            else:
                stack.append([c,1])
            if c==')' and stack[-1][1]==k and len(stack)>1 and stack[-2][1]>=k:
                stack.pop()
                stack[-1][1] -= k
                if not stack[-1][1]:
                    stack.pop()
        return ''.join(c*n for c,n in stack)
