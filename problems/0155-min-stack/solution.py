class MinStack:

    def __init__(self):
        self.vals = []
        self.mins = []  # mins[i] = minimum of vals[0..i]

    def push(self, val: int) -> None:
        mins = self.mins
        self.vals.append(val)
        mins.append(val if not mins or val < mins[-1] else mins[-1])

    def pop(self) -> None:
        self.vals.pop()
        self.mins.pop()

    def top(self) -> int:
        return self.vals[-1]

    def getMin(self) -> int:
        return self.mins[-1]
