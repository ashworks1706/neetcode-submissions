# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head

        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        
        return prev
        
        # we have to loop through heads 
        # store the old head
        # switch next next with old next

        # 1 - 2 - 3 - 0 

        # 2 - 1 - 3 - 0 
        # 2 - 3 - 1 - 0
        # 2 - 3 - 0 - 1  

        # 2 - 3 - 0 - 1  

        # 3 - 2 - 0 - 1  
        # 3 - 0 - 2 - 1
        # 3 - 0 - 1 - 2

        # 3 - 0 - 1 - 2

        # 0 - 3 - 1 - 2
        # 0 - 1 - 3 - 2
        # 0 - 1 - 2 - 3
        
          
