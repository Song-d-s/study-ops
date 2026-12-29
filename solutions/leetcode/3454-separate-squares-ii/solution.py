class Solution:
    def separateSquares(self, squares):
        xs = sorted({v for x,y,s in squares for v in (x,x+s)})
        pos = {x:i for i,x in enumerate(xs)}
        events = []
        for x,y,s in squares:
            events.append((y,1,pos[x],pos[x+s]))
            events.append((y+s,-1,pos[x],pos[x+s]))
        events.sort()
        n = len(xs)-1
        cnt = [0]*(4*n+4)
        length = [0]*(4*n+4)
        def update(i,l,r,a,b,d):
            if a<=l and r<=b:
                cnt[i] += d
            else:
                mid = (l+r)//2
                if a<mid:
                    update(2*i,l,mid,a,b,d)
                if b>mid:
                    update(2*i+1,mid,r,a,b,d)
            if cnt[i]:
                length[i] = xs[r]-xs[l]
            elif r==l+1:
                length[i] = 0
            else:
                length[i] = length[2*i]+length[2*i+1]
        strips = []
        last = events[0][0]
        area = 0
        for y,d,a,b in events:
            if y>last and length[1]:
                strips.append((last,y,length[1]))
                area += (y-last)*length[1]
            update(1,0,n,a,b,d)
            last = y
        for l,r,w in strips:
            if area<=2*(r-l)*w:
                return l+area/(2*w)
            area -= 2*(r-l)*w
        return last
