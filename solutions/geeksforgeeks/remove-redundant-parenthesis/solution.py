class Solution:
    def removeBrackets(self, s):
        out = list(s)
        stack = [[-1,3]]
        for i,c in enumerate(s):
            if c=='(':
                stack.append([i,3])
            elif c==')':
                j,pr = stack.pop()
                left = s[j-1] if j else '#'
                right = s[i+1] if i+1<len(s) else '#'
                keep = pr==1 and (left in '-*/' or right in '*/')
                if keep or (pr==2 and left=='/'): continue
                out[i]=out[j]=''
                stack[-1][1]=min(stack[-1][1],pr)
            elif c in '+-*/':
                stack[-1][1]=min(stack[-1][1],1 if c in '+-' else 2)
        return ''.join(out)
