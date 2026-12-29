class TweetCounts:
    def __init__(self):
        self.times={}
    def recordTweet(self,tweetName,time):
        from bisect import insort
        insort(self.times.setdefault(tweetName,[]),time)
    def getTweetCountsPerFrequency(self,freq,tweetName,startTime,endTime):
        from bisect import bisect_left,bisect_right
        step={'minute':60,'hour':3600,'day':86400}[freq]
        a=self.times.get(tweetName,[])
        ans=[0]*((endTime-startTime)//step+1)
        for t in a[bisect_left(a,startTime):bisect_right(a,endTime)]:
            ans[(t-startTime)//step]+=1
        return ans
