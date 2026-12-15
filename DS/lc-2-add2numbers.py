# Definition for singly-linked list.
import math

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        carry = 0
        temp = ListNode(0)
        current = temp
        while(l1 and l2):
            total = l1.val + l2.val + carry
            carry = math.floor(total / 10)
            current.next = ListNode(total % 10)
            current = current.next
            l1 = l1.next
            l2 = l2.next
        while l1:
            total = l1.val + carry
            carry = math.floor(total / 10)
            current.next = ListNode(total % 10)
            current = current.next
            l1 = l1.next
        while l2:
            total = l2.val + carry
            carry = math.floor(total / 10)
            current.next = ListNode(total % 10)
            current = current.next
            l2 = l2.next
        if carry:
            current.next = ListNode(carry)
        return temp.next


list1 = ListNode(2)
list2 = ListNode(3)

solution = Solution()
result = solution.addTwoNumbers(list1, list2)
print(result.val)
        