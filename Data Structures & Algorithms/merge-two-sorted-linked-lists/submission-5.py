# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy
        list1curr= list1
        list2curr = list2

        while curr and (list1curr or list2curr):
            #print(list1curr, list2curr)
            if not list1curr or list2curr and list2curr.val <= list1curr.val:
                curr.next=list2curr
                list2curr = list2curr.next
            elif not list2curr or list2curr and  list1curr.val <= list2curr.val:
                curr.next = list1curr
                list1curr = list1curr.next
            curr = curr.next
        return dummy.next
                
        