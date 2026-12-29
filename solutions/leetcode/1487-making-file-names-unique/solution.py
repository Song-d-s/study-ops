class Solution:
    def getFolderNames(self,names):
        taken={}
        out=[]
        for s in names:
            if s in taken:
                k=taken[s]
                while f'{s}({k})' in taken: k+=1
                taken[s]=k+1
                s=f'{s}({k})'
            taken[s]=1
            out.append(s)
        return out
