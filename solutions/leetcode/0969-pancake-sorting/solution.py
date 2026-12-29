class Solution:
    def pancakeSort(self,arr):
        ans=[]
        for k in range(len(arr),1,-1):
            i=arr.index(k)+1
            if i==k: continue
            if i>1:
                ans.append(i)
                arr[:i]=arr[:i][::-1]
            ans.append(k)
            arr[:k]=arr[:k][::-1]
        return ans
