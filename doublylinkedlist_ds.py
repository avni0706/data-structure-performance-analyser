import time

class ArrayDS:
    def __init__(self):
        self.arr = []

    def insert(self, value):
        start = time.perf_counter()
        self.arr.append(value)
        end = time.perf_counter()
        return self.arr, end - start

    def read(self, index):
        start = time.perf_counter()
        value = self.arr[index]
        end = time.perf_counter()
        return value, end - start

    def update(self, index, value):
        start = time.perf_counter()
        self.arr[index] = value
        end = time.perf_counter()
        return self.arr, end - start

    def delete(self, index):
        start = time.perf_counter()
        self.arr.pop(index)
        end = time.perf_counter()
        return self.arr, end - start
    
    def sort_array(self, order="asc"):
        start = time.perf_counter()
        reverse = True if order == "desc" else False
        self.arr.sort(key=lambda x: str(x), reverse=reverse)
        end = time.perf_counter()
        return self.arr, end - start
