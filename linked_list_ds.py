import time

class DoublyLinkedListDS:

    class Node:
        def __init__(self, data):
            self.data = data
            self.prev = None
            self.next = None

    def __init__(self):
        self.head = None

    def to_list(self):
        arr = []
        cur = self.head
        while cur:
            arr.append(cur.data)
            cur = cur.next
        return arr

    # INSERT
    def insert(self, value):
        start = time.perf_counter()

        new_node = self.Node(value)

        if not self.head:
            self.head = new_node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next

            cur.next = new_node
            new_node.prev = cur

        end = time.perf_counter()
        return self.to_list(), end - start

    # UPDATE
    def update(self, index, value):
        start = time.perf_counter()

        cur = self.head
        i = 0

        while cur and i < index:
            cur = cur.next
            i += 1

        if cur:
            cur.data = value

        end = time.perf_counter()
        return self.to_list(), end - start

    # DELETE
    def delete(self, index):
        start = time.perf_counter()

        cur = self.head
        i = 0

        while cur and i < index:
            cur = cur.next
            i += 1

        if not cur:
            end = time.perf_counter()
            return self.to_list(), end - start

        # delete head
        if cur.prev is None:
            self.head = cur.next
            if self.head:
                self.head.prev = None
        else:
            cur.prev.next = cur.next
            if cur.next:
                cur.next.prev = cur.prev

        end = time.perf_counter()
        return self.to_list(), end - start
    
     # ✅ NEW : backward traversal
    def to_list_backward(self):
        arr = []
        cur = self.head

        if not cur:
            return arr

        # go to tail
        while cur.next:
            cur = cur.next

        # traverse backward
        while cur:
            arr.append(cur.data)
            cur = cur.prev

        return arr
