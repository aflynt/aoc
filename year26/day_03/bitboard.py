class BitboardNxN:
    def __init__(self, n: int):
        if n < 1:
            raise ValueError("Board dimension N must be >= 1")
        self.n = n
        self.board_mask = (1 << (n * n)) - 1
        
        # Dynamically compute edge masks
        self.col_0 = sum(1 << (row * n) for row in range(n))
        self.col_last = self.col_0 << (n - 1)
        
        self.not_col_0 = self.board_mask ^ self.col_0
        self.not_col_last = self.board_mask ^ self.col_last
        self.bb = 0

    def index(self, row: int, col: int) -> int:
        return row * self.n + col

    def set_bit(self, row: int, col: int) -> int:
        bb = self.bb
        self.bb =  bb | (1 << (row * self.n + col))
        return self.bb

    def clear_bit(self, row: int, col: int) -> int:
        bb = self.bb
        return bb & ~(1 << (row * self.n + col))

    def get_bit(self, row: int, col: int) -> bool:
        bb = self.bb
        return bool((bb >> (row * self.n + col)) & 1)

    def count_bits(self) -> int:
        """Counts the number of set bits in the bitboard."""
        bb = self.bb
        count = 0
        while bb:
            bb &= bb - 1  # Clear the least significant bit set
            count += 1
        return count

    # Cardinal Shifts
    def shift_north(self) -> int:
        self.bb = (self.bb << self.n) & self.board_mask
        return self.bb

    def shift_south(self) -> int:
        self.bb = self.bb >> self.n
        return self.bb

    def shift_east(self) -> int:
        self.bb = ((self.bb & self.not_col_last) << 1) & self.board_mask
        return self.bb

    def shift_west(self) -> int:
        self.bb = (self.bb & self.not_col_0) >> 1
        return self.bb

    # Helpers
    def iter_bits(self):
        bb = self.bb
        """Yields (row, col) tuples for every set bit."""
        while bb:
            lsb = bb & -bb
            idx = lsb.bit_length() - 1
            yield divmod(idx, self.n)
            bb ^= lsb

    def format_board(self) -> str:
        bb = self.bb
        lines = []
        for row in range(self.n - 1, -1, -1):
            cells = [
                "1" if (bb >> (row * self.n + col)) & 1 else "."
                for col in range(self.n)
            ]
            lines.append(f"R{row:<2}: " + " ".join(cells))
        header = "     " + " ".join(f"C{c}" for c in range(self.n))
        lines.append(header)
        return "\n".join(lines)
