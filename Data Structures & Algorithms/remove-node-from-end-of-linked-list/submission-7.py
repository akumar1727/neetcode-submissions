# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if head.next == None:
            return None

        #find diff

        endp = head
        diffcount = n

        while diffcount > 1:
            endp = endp.next
            diffcount -= 1
        
        curr = head
        prev = None

        while endp.next:
            prev = curr
            curr = curr.next
            endp = endp.next
        if prev == None:
            return head.next
        prev.next = curr.next
        return head
        

        