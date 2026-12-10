# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        dummy=ListNode(-1)
        curr=dummy
        carry=0
        total=0
        while(l1 is not None or l2 is not None):
            a=l1.val if l1 else 0
            b=l2.val if l2 else 0
            total=a+b+carry
            dummy.next=ListNode(total%10)
            dummy=dummy.next
            carry=total//10
            if(l1 is not None):
                l1=l1.next
            if(l2 is not None):
                l2=l2.next
        if(carry>0):
            dummy.next=ListNode(carry)
        return curr.next