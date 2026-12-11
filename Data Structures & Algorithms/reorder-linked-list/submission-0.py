# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        cur = head
        while cur.next:
            end = cur 
            nxt = cur.next
            end_1 = None

            while end.next:
                end_1 = end
                end = end.next

            if end_1:
                end_1.next = None
            cur.next = end
            if end != nxt:
                end.next = nxt
            else:
                break
            cur = nxt