# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if head.next == None:
            return None

        # find length:
        length = 0
        curr=head
        while curr:
            length += 1
            curr = curr.next
        #print(length)
        counter = length - n
        prev = None
        curr = head
        while curr and counter > 0:
            prev = curr
            curr = curr.next
            
            counter -= 1
        #print(prev.val,curr.val)
        if prev == None:
            return head.next
        prev.next = curr.next
        return head
        