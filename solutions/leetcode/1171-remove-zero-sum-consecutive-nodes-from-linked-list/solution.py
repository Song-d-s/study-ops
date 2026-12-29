class Solution:
    def removeZeroSumSublists(self,head):
        dummy=ListNode(0,head)
        last={}
        p=dummy
        s=0
        while p:
            s+=p.val
            last[s]=p
            p=p.next
        p=dummy
        s=0
        while p:
            s+=p.val
            p.next=last[s].next
            p=p.next
        return dummy.next
