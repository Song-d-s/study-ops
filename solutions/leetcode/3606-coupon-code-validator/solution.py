class Solution:
    def validateCoupons(self, code, businessLine, isActive):
        order = ['electronics','grocery','pharmacy','restaurant']
        valid = []
        for c,b,active in zip(code,businessLine,isActive):
            if active and b in order and c and all(x.isalnum() or x=='_' for x in c):
                valid.append((order.index(b),c))
        return [c for _,c in sorted(valid)]
