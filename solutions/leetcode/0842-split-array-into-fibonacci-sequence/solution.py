class Solution:
    def splitIntoFibonacci(self,num):
        seq=[]
        def search(i):
            if i==len(num): return len(seq)>=3
            x=0
            for j in range(i,len(num)):
                if j>i and num[i]=='0': break
                x=x*10+int(num[j])
                if x>=2**31: break
                if len(seq)>=2:
                    target=seq[-1]+seq[-2]
                    if x<target: continue
                    if x>target: break
                seq.append(x)
                if search(j+1): return True
                seq.pop()
            return False
        return seq if search(0) else []
