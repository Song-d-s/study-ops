def maxDisjointInterval(arr):
    ans=[]
    for x,y in sorted(arr,key=lambda p:(p[1],p[0])):
        if not ans or x>ans[-1][1]:
            ans.append([x,y])
    return ans
