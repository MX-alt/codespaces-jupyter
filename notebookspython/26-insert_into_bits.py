class Solution:
    def insertBits(self, N: int, M: int, i: int, j: int) -> int:
        left_mask = (~0 << (j + 1)) if j < 31 else 0
        right_mask = (1 << i) - 1
        mask = left_mask | right_mask

        n_cleared = N & mask

        m_shifted = M << i

        return n_cleared | m_shifted
