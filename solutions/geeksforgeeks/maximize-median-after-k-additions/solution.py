class Solution:
    def maximizeMedian(self, arr, k):
        arr.sort()
        n = len(arr)
        i = (n-1)//2
        level = arr[i]
        for j in range(i+1,n):
            cost = (arr[j]-level)*(j-i)
            if cost > k:
                if j == i+1 and n%2 == 0:
                    return (level+arr[j]+k)//2
                return level + k//(j-i)
            k -= cost
            level = arr[j]
        return level + k//(n-i)
