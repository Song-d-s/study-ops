class Solution:
    def numSubmat(self,mat):
        heights=[0]*len(mat[0])
        ans=0
        for row in mat:
            stack=[]
            count=0
            for i,v in enumerate(row):
                heights[i]=heights[i]+1 if v else 0
                h=heights[i]
                width=1
                while stack and stack[-1][0]>=h:
                    x,n=stack.pop()
                    count-=x*n
                    width+=n
                count+=h*width
                stack.append((h,width))
                ans+=count
        return ans
