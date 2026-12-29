class Solution:
    def countCompleteSubstrings(self, word, k):
        a = [ord(c)-97 for c in word]
        ans = 0
        for d in range(1,27):
            size = d*k
            if size>len(a):
                break
            count = [0]*26
            valid = start = 0
            for i,x in enumerate(a):
                if i and abs(x-a[i-1])>2:
                    start = i
                valid -= count[x]==k
                count[x] += 1
                valid += count[x]==k
                if i>=size:
                    y = a[i-size]
                    valid -= count[y]==k
                    count[y] -= 1
                    valid += count[y]==k
                if valid==d and i-start+1>=size:
                    ans += 1
        return ans
