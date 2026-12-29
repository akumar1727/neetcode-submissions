# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head == None:
            return None
        if head.next == None:
            return None
        if head and head.next and head.next.next == None:
            return None

        #find midpoint
        endp = head.next
        slow = head

        while endp and endp.next:
            slow = slow.next
            endp = endp.next.next
        midp=slow.next
        slow.next = None

        #print(midp.val)

        #reverse second half

        prev = None
        curr = midp
        while curr:
            nex = curr.next
            curr.next = prev
            prev=curr
            curr=nex
        
        ult = prev
        curr = head
       

        #reorder
        while ult:
            #print (curr.val,ult.val)
            nex = curr.next
            pen = ult.next
            curr.next = ult
            curr = curr.next
            curr.next = nex
            curr = curr.next
            ult = pen

        