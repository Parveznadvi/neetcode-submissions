# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        num1=0
        multiplier=1
        while l1!=None:
            num1=(l1.val*multiplier)+num1
            multiplier=multiplier*10
            l1=l1.next
        
        num2=0
        multiplier=1
        while l2!=None:
            num2=(l2.val*multiplier)+num2
            multiplier=multiplier*10
            l2=l2.next

        total=num1+num2

        if total==0:
            result=ListNode(0)
            return result

        dummy=ListNode(-1)
        result=dummy
        while total>0:
            dummy.next=ListNode(total%10)
            dummy=dummy.next
            total=total//10

        return result.next

