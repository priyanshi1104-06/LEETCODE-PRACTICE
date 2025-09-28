class Solution(object):
    def mergeKLists(self, lists):
        heap = []
        #put first nide of each list into heap
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(heap,(node.val, i, node))
        dummy = ListNode()
        curr = dummy

        while heap:
            val, i, node = heapq.heappop(heap)
            curr.next = node
            curr = curr.next

            if node.next: #push next node from same list
                heapq.heappush(heap, (node.next.val, i,node.next))
        return dummy.next
