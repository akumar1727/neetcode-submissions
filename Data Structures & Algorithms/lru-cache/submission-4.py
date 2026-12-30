# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, prev=None, next = None):
        self.val = val
        self.next = next
        self.prev = prev

class LRUCache:

    def __init__(self, capacity: int):
        self.hashmap = {}
        self.capacity = capacity
        self.currentCap = 0
        self.begin = ListNode()
        self.end = ListNode()
        self.begin.next = self.end
        self.end.prev = self.begin
        

    def get(self, key: int) -> int:
        #print(self.hashmap)
        if key in self.hashmap:
            node = self.hashmap[key][1]
            node.prev.next = node.next
            node.next.prev = node.prev

            lastNode = self.end.prev

            lastNode.next = node
            node.next = self.end
            self.end.prev = node
            node.prev = lastNode

            return self.hashmap[key][0]
        return -1
        

    def put(self, key: int, value: int) -> None:
        # if already exists
        if key in self.hashmap:
            existingtuple = self.hashmap[key]
            self.hashmap[key] = (value,existingtuple[1])
            node = existingtuple[1]
            node.prev.next = node.next
            node.next.prev = node.prev

            lastNode = self.end.prev

            lastNode.next = node
            node.next = self.end
            self.end.prev = node
            node.prev = lastNode
            return None

        self.currentCap += 1
        lastNode = self.end.prev
        newNode = ListNode(key,lastNode,self.end)
        lastNode.next =newNode
        self.end.prev = newNode
        self.hashmap[key] = (value,newNode)
        if self.currentCap > self.capacity:
            firstNode = self.begin.next
            self.begin.next = firstNode.next
            firstNode.next.prev = self.begin
            del self.hashmap[firstNode.val]
            self.currentCap -= 1

        
