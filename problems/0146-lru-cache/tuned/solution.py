# @algo Lists addressed directly by the key (at most 10001) instead of a dict and node objects; the JIT needs no calls that way
HEAD = 10001  # after the largest key


class LRUCache:
    def __init__(self, capacity: int):
        self.unused = capacity
        self.value = [-1] * (HEAD + 1)  # -1: not in the cache
        # ring through HEAD: its next is the most, its prev the least recently used key
        self.prev = [HEAD] * (HEAD + 1)
        self.next = [HEAD] * (HEAD + 1)

    def get(self, key: int) -> int:
        value = self.value[key]
        if value >= 0:
            prev, next = self.prev, self.next
            a, b = prev[key], next[key]  # unlink
            next[a] = b
            prev[b] = a
            first = next[HEAD]  # push to the front
            prev[key] = HEAD
            next[key] = first
            prev[first] = next[HEAD] = key
        return value

    def put(self, key: int, value: int) -> None:
        prev, next = self.prev, self.next
        if self.value[key] >= 0:
            a, b = prev[key], next[key]  # unlink
            next[a] = b
            prev[b] = a
        elif self.unused:
            self.unused -= 1
        else:
            last = prev[HEAD]  # evict
            self.value[last] = -1
            a = prev[last]
            next[a] = HEAD
            prev[HEAD] = a
        self.value[key] = value
        first = next[HEAD]  # push to the front
        prev[key] = HEAD
        next[key] = first
        prev[first] = next[HEAD] = key
