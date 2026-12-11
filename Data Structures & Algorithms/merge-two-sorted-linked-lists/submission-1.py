# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1 and not list2:
            return None
        if not list1:
            return list2
        if not list2:
            return list1
        
        i = None
        if list1.val > list2.val:
            i = list2
            list2 = list2.next
        else:
            i = list1
            list1 = list1.next

        head = i

        while list1 and list2:
            if list1.val > list2.val:
                i.next = list2
                list2 = list2.next
            else:
                i.next = list1
                list1 = list1.next
            i = i.next
            
        if list1:
            i.next = list1
        elif list2:
            i.next = list2

        return head