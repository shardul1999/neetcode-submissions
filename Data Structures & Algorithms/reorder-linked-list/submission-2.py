# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reversing(self,head:Optional[ListNode]) -> None:
        prev=None
        while head:
            temp=head.next
            head.next=prev
            prev=head
            head=temp
        return prev

    def reorderList(self, head: Optional[ListNode]) -> None:
        if head.next is None: return
        n=0
        slow=head
        fast=head
        dummy=ListNode()
        dummy.next=slow
        while fast and fast.next:
            dummy=slow
            slow=slow.next
            fast=fast.next.next
        dummy.next=None
        half=self.reversing(slow)
        ans=head
        flag=1
        while head:
            if flag:
                temp=head.next
                head.next=half
                head=temp
                flag=0
            else:
                temp=half.next
                half.next=head
                half=temp
                flag=1
        head=ans