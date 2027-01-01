# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        n1=0
        temp=head
        while temp!=None:
            n1+=1
            temp=temp.next
        if n1==1:
            return None
        n2=n1-n
        if n2==0:
            return head.next
        else:
            temp=head
            while n2>1:
                n2-=1
                temp=temp.next
            temp.next=temp.next.next            
        return head