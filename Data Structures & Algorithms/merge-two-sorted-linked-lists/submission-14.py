# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        '''
        list 1 = 1, 2, 4
        list 2 = 1, 3, 5

        answer = 1, 1, 2, 3, 4, 5

        work: 
        answer = ListNode()
        l1 = None
        l2 = 5
        
        while l1 and l2: 
        answer = winner(l1 <= l2) if cases: l1 <= l2, else if l2 < l1)
        l1 = l1.next
        else
        l2 = l2.next
        answer = 1, 1, 2, 3, 4,

        if l1 or l2 is empty then append rest of the other list 
        '''
        head = answer = ListNode()
        while list1 and list2: 
            if list1.val <= list2.val: 
                answer.next = list1
                list1 = list1.next
            else: 
                answer.next = list2
                list2 = list2.next
            answer = answer.next
        if list1: 
            answer.next = list1
        elif list2: 
            answer.next = list2
        
        return head.next

        '''
        l1 = None
        l2 = 5
        None, 1, 1, 2, 3, 4, 5, None
        '''

