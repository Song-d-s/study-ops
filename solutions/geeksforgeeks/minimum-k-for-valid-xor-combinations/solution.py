class Solution:
    def minimizeKForXOR(self, x, arr):
        n=1<<max(arr).bit_length()
        freq=[0]*n
        freq[0]=1
        v=0
        for y in arr:
            v^=y
            freq[v]+=1
        def transform(a):
            h=1
            while h<n:
                for i in range(0,n,2*h):
                    for j in range(i,i+h):
                        a[j],a[j+h]=a[j]+a[j+h],a[j]-a[j+h]
                h*=2
        transform(freq)
        pairs=[y*y for y in freq]
        transform(pairs)
        target=(2*x+len(arr)+1)*n
        for i,y in enumerate(pairs):
            target-=y
            if target<=0: return i
