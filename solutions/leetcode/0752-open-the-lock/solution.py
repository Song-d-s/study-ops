class Solution:
    def openLock(self,deadends,target):
        from collections import deque
        seen=set(deadends)
        if '0000' in seen: return -1
        seen.add('0000')
        queue=deque([('0000',0)])
        while queue:
            s,d=queue.popleft()
            if s==target: return d
            for i,c in enumerate(s):
                for step in (-1,1):
                    v=s[:i]+str((int(c)+step)%10)+s[i+1:]
                    if v not in seen:
                        seen.add(v)
                        queue.append((v,d+1))
        return -1
