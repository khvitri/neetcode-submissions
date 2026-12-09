class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-i for i in stones]
        heapq.heapify(heap)

        while len(heap) > 1:
            i1 = heapq.heappop(heap)
            i2 = heapq.heappop(heap)
            smashed = i1 - i2 # -((-i1) - (-i2))
            heapq.heappush(heap, smashed)
        
        return -heap[0] if heap else 0

