# Definition for singly-linked list.

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head: return None

        Newhead = head
        if head.next:
            Newhead = self.reverseList(head.next)
            head.next.next = head

        head.next = None

        return Newhead