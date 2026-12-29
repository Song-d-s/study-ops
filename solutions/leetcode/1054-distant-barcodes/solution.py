class Solution:
    def rearrangeBarcodes(self,barcodes):
        from collections import Counter
        a=[]
        for x,c in Counter(barcodes).most_common(): a.extend([x]*c)
        mid=(len(a)+1)//2
        barcodes[::2]=a[:mid]
        barcodes[1::2]=a[mid:]
        return barcodes
