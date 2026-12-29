class Solution:
    def mergeInBetween(self,list1,a,b,list2):
        prev=list1
        for _ in range(a-1): prev=prev.next
        tail=prev
        for _ in range(b-a+2): tail=tail.next
        prev.next=list2
        while list2.next: list2=list2.next
        list2.next=tail
        return list1
