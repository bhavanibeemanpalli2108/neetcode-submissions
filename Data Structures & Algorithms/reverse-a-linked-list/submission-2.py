# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None or head.next is None:
            return head
        # pre,cur,nxt=None,head,head.next
        # while cur is not None:
        #     cur.next=pre
        #     pre=cur
        #     cur=nxt
        #     if nxt is not None:
        #         nxt=nxt.next
        # return pre
        last=self.reverseList(head.next)
        head.next.next=head
        head.next=None
        return last