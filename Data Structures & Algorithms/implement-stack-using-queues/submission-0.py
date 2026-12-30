class MyStack:

    def __init__(self):
        self.queue = deque()

    def push(self, x: int) -> None:
        self.queue.append(x)

    def pop(self) -> int:
        """
        queue = [1,2]
        stack = [1,2]
        """
        curr = -1
        len_queue = len(self.queue)
        for i in range(len_queue):
            curr = self.queue.popleft()

            if i != len_queue - 1:
                self.queue.append(curr)
        return curr

    def top(self) -> int:
        curr = -1
        len_queue = len(self.queue)
        for i in range(len_queue):
            curr = self.queue.popleft()
            self.queue.append(curr)
        return curr

    def empty(self) -> bool:
        return len(self.queue) == 0


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()