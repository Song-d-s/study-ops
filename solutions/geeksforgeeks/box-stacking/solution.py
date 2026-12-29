class Solution:
    def maxHeight(self, height, width, length):
        boxes=[]
        for x,y,z in zip(height,width,length):
            a,b,c=sorted((x,y,z))
            boxes.extend([(a,b,c),(a,c,b),(b,c,a)])
        boxes.sort()
        dp=[]
        for i,(x,y,h) in enumerate(boxes):
            best=0
            for j in range(i):
                if boxes[j][0]<x and boxes[j][1]<y and dp[j]>best:
                    best=dp[j]
            dp.append(best+h)
        return max(dp)
