class Solution:
    def matchReplacement(self, s, sub, mappings):
        masks = {}
        allowed = {}
        for a,b in mappings:
            allowed.setdefault(a,set()).add(b)
        for i,c in enumerate(sub):
            for x in allowed.get(c,set())|{c}:
                masks[x] = masks.get(x,0)|(1<<i)
        state = 0
        goal = 1<<(len(sub)-1)
        for c in s:
            state = ((state<<1)|1)&masks.get(c,0)
            if state&goal:
                return True
        return False
