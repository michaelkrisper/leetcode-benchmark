# @algo No heap: counts every value (the range is known) and moves the median by at most one value; bytearray.find (C code) finds the next existing value
LIM = 10**5


class MedianFinder:

    def __init__(self):
        self.count = defaultdict(int)
        self.exists = bytearray(2 * LIM + 1)
        self.n = self.low = self.below = 0  # low: lower median, below: how many numbers are smaller

    def addNum(self, num: int) -> None:
        x = num + LIM
        count = self.count
        count[x] += 1
        self.exists[x] = 1
        n = self.n = self.n + 1
        low = self.low
        if n == 1:
            self.low = x
            return
        below = self.below
        if x < low:
            below += 1
        middle = (n - 1) >> 1
        if below > middle:
            self.low = low = self.exists.rfind(1, 0, low)
            below -= count[low]
        elif below + count[low] <= middle:
            below += count[low]
            self.low = self.exists.find(1, low + 1)
        self.below = below

    def findMedian(self) -> float:
        low = self.low
        if self.n & 1 or self.below + self.count[low] > self.n >> 1:
            return low - LIM
        return (low + self.exists.find(1, low + 1)) / 2 - LIM
