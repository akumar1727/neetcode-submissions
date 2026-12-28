# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 == None:
            return list2
        if list2 == None:
            return list1
        if list1.val < list2.val:
            head = list1
            list1curr= head.next
            list2curr=list2
        else:
            head= list2
            list2curr=head.next
            list1curr=list1
        curr=head

        while curr and (list1curr or list2curr):
            #print(list1curr, list2curr)
            if not list1curr or list2curr and  list2curr.val <= list1curr.val:
                curr.next=list2curr
                list2curr = list2curr.next
            elif not list2curr or list1curr and list1curr.val < list2curr.val:
                curr.next = list1curr
                list1curr = list1curr.next
            curr = curr.next
        return head
                
        