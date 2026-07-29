# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: ListNode) -> ListNode:
        if not head or not head.next:
            return None

        slow = head
        fast = head
        has_cycle = False

        # 1. 快慢指针寻找相遇点
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                has_cycle = True
                break

        # 如果没有环，返回 None
        if not has_cycle:
            return None

        # 2. 寻找环的起点
        slow = head
        while slow != fast:
            slow = slow.next
            fast = fast.next

        return slow
