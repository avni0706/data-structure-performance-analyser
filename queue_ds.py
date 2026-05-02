import time

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedListDS:
    def __init__(self):
        self.head = None

    def to_list(self):
        arr = []
        curr = self.head
        while curr:
            arr.append(curr.data)
            curr = curr.next
        return arr

    # INSERT AT END → O(n)
    def insert(self, value):
        start = time.perf_counter()

        new_node = Node(value)

        if not self.head:
            self.head = new_node
        else:
            curr = self.head
            while curr.next:
                curr = curr.next
            curr.next = new_node

        end = time.perf_counter()
        return self.to_list(), end - start

    # READ BY INDEX → O(n)
    def read(self, index):
        start = time.perf_counter()

        curr = self.head
        count = 0
        while curr:
            if count == index:
                end = time.perf_counter()
                return curr.data, end - start
            curr = curr.next
            count += 1

        end = time.perf_counter()
        return None, end - start

    # UPDATE BY INDEX → O(n)
    def update(self, index, value):
        start = time.perf_counter()

        curr = self.head
        count = 0
        while curr:
            if count == index:
                curr.data = value
                break
            curr = curr.next
            count += 1

        end = time.perf_counter()
        return self.to_list(), end - start

    # DELETE BY INDEX → O(n)
    def delete(self, index):
        start = time.perf_counter()

        if not self.head:
            return [], 0

        if index == 0:
            self.head = self.head.next
        else:
            curr = self.head
            count = 0
            while curr.next:
                if count + 1 == index:
                    curr.next = curr.next.next
                    break
                curr = curr.next
                count += 1

        end = time.perf_counter()
        return self.to_list(), end - start
