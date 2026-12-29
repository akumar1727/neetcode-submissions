# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # if head.next == None:
        #     return None

        #find diff

        endp = head
        diffcount = n

        while diffcount > 1:
            endp = endp.next
            diffcount -= 1
        dummy = ListNode()
        dummy.next = head
        curr = dummy

        while endp.next:
            curr = curr.next
            endp = endp.next
        curr.next = curr.next.next
        return dummy.next
        

        