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

def count_bits(bb: int) -> int:
    """Counts the number of set bits in the bitboard."""
    count = 0
    while bb:
        bb &= bb - 1  # Clear the least significant bit set
        count += 1
    return count


def print_board(bb: int, board_n:int = 5) -> None:
    grid = BitboardNxN(board_n)
    print(grid.format_board(bb))

# make a square board starting at (0,0) and ending at (N,N)
def make_square_board(N: int, board_n:int = 5) -> int:
    sq_ons = [(0,0), (0,N-1), (N-1,0), (N-1,N-1)]
    bb = 0
    grid = BitboardNxN(board_n)
    for row, col in sq_ons:
        bb = grid.set_bit(bb, row, col)
    return bb


def find_overlaps(bb_sq: int, bb_std: int, board_n:int = 5):
    grid = BitboardNxN(board_n)
    N_HITS = 0
    for r in range(board_n):
        for c in range(board_n):
            # shift east and compare with bb_std
            bb_shift = bb_sq

            bb_shift = grid.shift_dir_n(bb_shift, 'N', r)
            bb_shift = grid.shift_dir_n(bb_shift, 'E', c)

            # print(f"shifted board = ")
            # print_board(bb_shift, board_n)

            bb_cmp = bb_shift & bb_std
            N = count_bits(bb_cmp)
            if N == 4:
                #print(f"All 4 squares overlap after N,E shifts = {r}, {c}")
                #print(f"------------------------------")
                #print_board(bb_cmp, board_n)
                print(f".",end='')
                N_HITS += 1

    return N_HITS


def make_from_strs(strs: list[str]) -> int:
    '''
    make board with the following pattern:
    0 4 #.###
    1 3 .##.#
    2 2 ##.##
    3 1 .#.#.
    4 0 .##.#
    '''
    bb = 0
    N = len(strs[0])
    grid = BitboardNxN(N)
    print(f"N = {N}")
    
    for i, line in enumerate(strs):
        row = N - i - 1
        for col, char in enumerate(line):
            if char == '#':
                bb = grid.set_bit(bb, row, col)
    return bb

def p1():
    fname = 'grid.txt'

    with open(fname, 'r') as f:
        lines = f.readlines()

    b_strs = [L.rstrip() for L in lines]

    NN = len(b_strs[0])
    grid = BitboardNxN(NN)
    bb_std = make_from_strs(b_strs)

    # brep = grid.format_board(bb_std)
    # print(f" bb_std = ")
    # print(brep)

    N_TOTAL = 0

    for i in range(NN+1):
        if i <2:
            continue
        bb_sq_i = make_square_board(i, NN)
        #print(f" sq_{i}\NN"+grid.format_board(bb_sq_i))
        N_SUBHITS = find_overlaps(bb_sq_i, bb_std, NN)
        print(f"\ni = {i}: hits = {N_SUBHITS}\n")
        N_TOTAL += N_SUBHITS

    print(f"Total number of hits = {N_TOTAL}")