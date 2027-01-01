# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        s1=''
        s2=''
        while l1:
            s1+=str(l1.val)
            l1=l1.next
        while l2:
            s2+=str(l2.val)
            l2=l2.next
        s=str(int(s1[::-1])+int(s2[::-1]))
        s=s[::-1]
        head=ListNode(int(s[0]))
        temp=head
        for i in range(1,len(s)):
            head.next=ListNode(int(s[i]))
            head=head.next
        return temp