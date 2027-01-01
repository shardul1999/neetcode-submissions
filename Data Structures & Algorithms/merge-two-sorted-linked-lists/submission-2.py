# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        a=list1
        b=list2
        while a and b:
            if a.val<b.val:
                while a.next and a.next.val<=b.val:
                    a=a.next
                temp=a.next
                a.next=b
                a=temp
            else:
                while b.next and b.next.val<=a.val:
                    b=b.next
                temp=b.next
                b.next=a
                b=temp
        # print(list1.val,' ',list2.val)
        if list1 is None:
            return list2
        elif list2 is None:
            return list1
        elif list1.val<list2.val:
            return list1
        else:
            return list2