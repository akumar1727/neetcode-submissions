# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # A -> B -> C -> D
        # A <- B    C -> D
        if head == None:
            return None
        if head.next == None:
            return head
        prev = None
        curr = head
        nex = curr.next
        while True:
            curr.next = prev
            prev = curr
            if nex == None:
                break
            curr= nex
           
            nex = curr.next
       
        return curr
            
        