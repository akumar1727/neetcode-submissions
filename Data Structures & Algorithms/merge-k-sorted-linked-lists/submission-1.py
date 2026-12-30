# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:  
    def mergetwolists(self,list1,list2):
       
        dummy = ListNode()
        curr = dummy

        while list1 and list2:
            #print(list1.val,list2.val)
            if list1.val > list2.val:
                
                curr.next = list2
                list2 = list2.next
            else:
                curr.next = list1
                list1 = list1.next
            curr = curr.next
        if not list1:
            curr.next=list2
        else:
            curr.next = list1
        return dummy.next

    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) == 0:
            return None
        if len(lists) ==  1:
            return lists[0]
        elif len(lists) == 2:
            return self.mergetwolists(lists[0],lists[1])
        else:
            mid = (len(lists)-1)//2
            return self.mergetwolists(self.mergeKLists(lists[0:mid]),self.mergeKLists(lists[mid:len(lists)]))
        