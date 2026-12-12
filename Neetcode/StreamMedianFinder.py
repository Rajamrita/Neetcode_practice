
import heapq

class MedianFinder:

    def __init__(self):
        # Max heap (lower half)
        self.small = []

        # Min heap (upper half)
        self.large = []

    def addNum(self, num: int) -> None:

        heapq.heappush(self.small, -num)

        # Maintain correct order
        if self.small and self.large and (-self.small[0] > self.large[0]):
            val = -heapq.heappop(self.small)
            heapq.heappush(self.large, val)

        # Balance both heaps
        if len(self.small) > len(self.large) + 1:
            val = -heapq.heappop(self.small)
            heapq.heappush(self.large, val)

        elif len(self.large) > len(self.small) + 1:
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -val)

    def findMedian(self) -> float:

        if len(self.small) > len(self.large):
            return float(-self.small[0])

        if len(self.large) > len(self.small):
            return float(self.large[0])

        return (-self.small[0] + self.large[0]) / 2.0


# Main program
obj = MedianFinder()

obj.addNum(1)
obj.addNum(2)
print(obj.findMedian())

obj.addNum(3)
print(obj.findMedian())

obj.addNum(4)
print(obj.findMedian())
