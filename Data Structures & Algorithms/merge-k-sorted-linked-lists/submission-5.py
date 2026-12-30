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
        return self.mergeKLists2(lists,0,len(lists)-1)

    def mergeKLists2(self,lists,listleft,listright):

        if listright-listleft == -1:
            return None
        elif listright-listleft ==  0:
            return lists[listleft]
        # elif listright-listleft == 1:
        #     return self.mergetwolists(lists[listleft],lists[listright])
        else:
            mid = (listleft+listright)//2
            return self.mergetwolists(self.mergeKLists2(lists,listleft,mid),self.mergeKLists2(lists,mid+1,listright))
        