class Solution:
    def prisonAfterNDays(self,cells,n):
        seen={}
        while n:
            key=tuple(cells)
            if key in seen:
                n%=(seen[key]-n)
                if not n: break
            seen[key]=n
            cells=[0]+[int(a==b) for a,b in zip(cells,cells[2:])]+[0]
            n-=1
        return cells
