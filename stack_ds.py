import time

class QueueDS:
    def __init__(self):
        self.queue = []

    def enqueue(self, value):
        start = time.perf_counter()
        self.queue.append(value)      # insert at rear
        end = time.perf_counter()
        return self.queue, end - start

    def dequeue(self):
        start = time.perf_counter()

        if not self.queue:
            end = time.perf_counter()
            return None, end - start, False   # empty queue

        value = self.queue.pop(0)     # remove from front (FIFO)
        end = time.perf_counter()
        return value, end - start, True

    def to_list(self):
        return self.queue