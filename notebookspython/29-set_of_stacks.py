class StackOfPlates:

    def __init__(self, cap: int):
        self.capacity = cap
        self.stacks = []  # 存储所有的子栈

    def push(self, val: int) -> None:
        if self.capacity <= 0:
            return
        
        # 如果当前有子栈，且最后一个子栈还没满，就压入最后一个子栈
        if self.stacks and len(self.stacks[-1]) < self.capacity:
            self.stacks[-1].append(val)
        else:
            # 否则新建一个子栈
            self.stacks.append([val])

    def pop(self) -> int:
        # 清理掉尾部可能残留的空栈
        while self.stacks and not self.stacks[-1]:
            self.stacks.pop()
        
        if not self.stacks:
            return -1
        
        val = self.stacks[-1].pop()
        
        # 弹出后如果最后一个栈空了，顺便将其移除
        if not self.stacks[-1]:
            self.stacks.pop()
            
        return val

    def popAt(self, index: int) -> int:
        # 检查索引是否越界
        if index < 0 or index >= len(self.stacks):
            return -1
        
        # 检查指定的子栈是否存在且不为空
        if not self.stacks[index]:
            return -1
        
        val = self.stacks[index].pop()
        
        # 关键点：当某个栈为空时，应当删除该栈
        if not self.stacks[index]:
            self.stacks.pop(index)
            
        return val
