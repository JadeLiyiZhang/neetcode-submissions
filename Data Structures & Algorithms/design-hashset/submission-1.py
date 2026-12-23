class HashNode:
    def __init__(self, val) -> None:
        self.val = val
        self.next = None

class MyHashSet:

    def __init__(self):
        self.hash_set = [HashNode(None) for _ in range(10000)]


    def add(self, key: int) -> None:
        head = self.hash_set[key % 10000]
        cur = head
        while cur.next:
            if cur.next.val == key:
                return
            cur = cur.next
        cur.next = HashNode(val = key)

    def remove(self, key: int) -> None:
        head = self.hash_set[key % 10000]
        cur = head
        while cur.next:
            if cur.next.val == key:
                cur.next = cur.next.next
                return
            cur = cur.next


    def contains(self, key: int) -> bool:
        head = self.hash_set[key % 10000]
        cur = head
        while cur:
            if cur.val == key:
                return True
            cur = cur.next
        return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)