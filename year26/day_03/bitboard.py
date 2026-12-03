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

    def index(self, row: int, col: int) -> int:
        return row * self.n + col

    def set_bit(self, bb:int, row: int, col: int) -> int:
        return bb | (1 << (row * self.n + col))

    def clear_bit(self, bb:int, row: int, col: int) -> int:
        return bb & ~(1 << (row * self.n + col))

    def get_bit(self, bb:int, row: int, col: int) -> bool:
        return bool((bb >> (row * self.n + col)) & 1)

    def count_bits(self, bb:int) -> int:
        """Counts the number of set bits in the bitboard."""
        count = 0
        while bb:
            bb &= bb - 1  # Clear the least significant bit set
            count += 1
        return count

    # Cardinal Shifts
    def shift_north(self, bb:int) -> int:
        return (bb << self.n) & self.board_mask

    def shift_south(self, bb:int) -> int:
        return bb >> self.n

    def shift_east(self, bb:int) -> int:
        return ((bb & self.not_col_last) << 1) & self.board_mask

    def shift_west(self, bb:int) -> int:
        return (bb & self.not_col_0) >> 1

    def shift_dir(self, bb:int, direction: str) -> int:
        """Shifts the bitboard in the specified direction."""
        if direction == 'N':
            return self.shift_north(bb)
        elif direction == 'S':
            return self.shift_south(bb)
        elif direction == 'E':
            return self.shift_east(bb)
        elif direction == 'W':
            return self.shift_west(bb)
        else:
            raise ValueError(f"Invalid direction: {direction}")

    def shift_dir_n(self, bb: int, direction: str, n: int) -> int:
        """Shifts the bitboard in the specified direction n times."""
        for _ in range(n):
            bb = self.shift_dir(bb, direction)
        return bb

    # Helpers
    def iter_bits(self, bb:int):
        """Yields (row, col) tuples for every set bit."""
        while bb:
            lsb = bb & -bb
            idx = lsb.bit_length() - 1
            yield divmod(idx, self.n)
            bb ^= lsb

    def format_board(self, bb:int) -> str:
        lines = []
        for row in range(self.n - 1, -1, -1):
            cells = [
                "#" if (bb >> (row * self.n + col)) & 1 else "."
                for col in range(self.n)
            ]
            lines.append(f"R{row:<2}: " + " ".join(cells))
        header = "     " + " ".join(f"{c}" for c in range(self.n))
        lines.append(header)
        return "\n".join(lines)
