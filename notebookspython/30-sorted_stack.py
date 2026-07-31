class SortedStack:

    def __init__(self):
        self.stack = []       # 主栈（保持栈顶最小）
        self.temp_stack = []  # 辅助栈

    def push(self, val: int) -> None:
        while self.stack and self.stack[-1] < val:
            self.temp_stack.append(self.stack.pop())
        self.stack.append(val)
        while self.temp_stack:
            self.stack.append(self.temp_stack.pop())
    def pop(self) -> None:
        if self.isEmpty():
            return
        self.stack.pop()

    def peek(self) -> int:
        if self.isEmpty():
            return -1
        return self.stack[-1]

    def isEmpty(self) -> bool:
        return len(self.stack) == 0
