class Solution:
    def convertInteger(self, A: int, B: int) -> int:
        # 1. 异或运算
        xor_result = A ^ B
        
        # 2. 将结果限制在 32 位有符号/无符号整数范围内，防止负数导致无限循环
        xor_result &= 0xFFFFFFFF
        
        count = 0
        # 3. 统计 1 的个数
        while xor_result != 0:
            xor_result &= xor_result - 1  # 每次消去最右侧的一个 1
            count += 1
            
        return count
