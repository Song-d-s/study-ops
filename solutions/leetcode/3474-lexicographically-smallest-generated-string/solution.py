class Solution:
    def generateString(self, str1, str2):
        n,m = len(str1),len(str2)
        a = ['a']*(n+m-1)
        fixed = [False]*len(a)
        for i,v in enumerate(str1):
            if v=='T':
                for j,c in enumerate(str2,i):
                    if fixed[j] and a[j]!=c:
                        return ''
                    a[j] = c
                    fixed[j] = True
        pat = list(str2)
        for i,v in enumerate(str1):
            if v=='F' and a[i:i+m]==pat:
                for j in reversed(range(i,i+m)):
                    if not fixed[j]:
                        a[j] = 'b'
                        fixed[j] = True
                        break
                else:
                    return ''
        return ''.join(a)
