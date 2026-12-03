
BOARD_MASK = 0x01FFFFFF  # Bits 0..24 set
COL_0      = 0x00108421  # Bits 0, 5, 10, 15, 20
COL_4      = 0x01084210  # Bits 4, 9, 14, 19, 24

NOT_COL_0  = BOARD_MASK ^ COL_0
NOT_COL_4  = BOARD_MASK ^ COL_4


def set_bit(bb: int, row: int, col: int) -> int:
    return bb | (1 << (row * 5 + col))


def clear_bit(bb: int, row: int, col: int) -> int:
    return bb & ~(1 << (row * 5 + col))


def get_bit(bb: int, row: int, col: int) -> bool:
    return bool((bb >> (row * 5 + col)) & 1)

def count_bits(bb: int) -> int:
    """Counts the number of set bits in the bitboard."""
    count = 0
    while bb:
        bb &= bb - 1  # Clear the least significant bit set
        count += 1
    return count


# Directional Shifts
def shift_north(bb: int) -> int:
    return (bb << 5) & BOARD_MASK


def shift_south(bb: int) -> int:
    return bb >> 5


def shift_east(bb: int) -> int:
    return ((bb & NOT_COL_4) << 1) & BOARD_MASK


def shift_west(bb: int) -> int:
    return (bb & NOT_COL_0) >> 1

def shift_dir(bb: int, direction: str) -> int:
    """Shifts the bitboard in the specified direction."""
    if direction == 'N':
        return shift_north(bb)
    elif direction == 'S':
        return shift_south(bb)
    elif direction == 'E':
        return shift_east(bb)
    elif direction == 'W':
        return shift_west(bb)
    else:
        raise ValueError(f"Invalid direction: {direction}")
def shift_dir_n(bb: int, direction: str, n: int) -> int:
    """Shifts the bitboard in the specified direction n times."""
    for _ in range(n):
        bb = shift_dir(bb, direction)
    return bb

# Iteration & Visualization Helpers
def iter_bits(bb: int):
    """Yields the square index (0..24) of every set bit."""
    while bb:
        lsb = bb & -bb
        yield lsb.bit_length() - 1
        bb ^= lsb


def print_board(bb: int) -> None:
    """Prints the 5x5 grid with Row 4 at the top and Row 0 at the bottom."""
    for row in range(4, -1, -1):
        line = [
            "1" if (bb >> (row * 5 + col)) & 1 else "."
            for col in range(5)
        ]
        print(f"R{row}: " + " ".join(line))
    print("  C 0 1 2 3 4\n")

# make a square board starting at (0,0) and ending at (N,N)
def make_square_board(N: int) -> int:
    sq_ons = [(0,0), (0,N-1), (N-1,0), (N-1,N-1)]
    bb = 0
    for row, col in sq_ons:
        bb = set_bit(bb, row, col)
    return bb


def find_overlaps(bb_sq: int, bb_std: int):
    N_HITS = 0
    for r in range(5):
        for c in range(5):
            # shift east and compare with bb_std
            bb_shift = bb_sq
            bb_shift = shift_dir_n(bb_shift, 'N', r)
            bb_shift = shift_dir_n(bb_shift, 'E', c)
            bb_cmp_east = bb_shift & bb_std
            N = count_bits(bb_cmp_east)
            if N == 4:
                print(f"All 4 squares overlap after N,E shifts = {r}, {c}")
                print(f"------------------------------")
                print_board(bb_cmp_east)
                N_HITS += 1
            else:
                #print(f"no hit for r,c = {r}, {c} with {N} overlapping squares.")
                pass
    return N_HITS


# bb_std = 0  # All squares set
# ons = [(0,0),        (0,2),        (0,4),
#        #(1,0), (1,1), (1,2), (1,3), (1,4),
#        (2,0),        (2,2),        (2,4),
#        #(3,0), (3,1), (3,2), (3,3), (3,4),
#        (4,0),        (4,2),        (4,4)]
# for row, col in ons:
#     bb_std = set_bit(bb_std, row, col)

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
    for i, line in enumerate(strs):
        row = 4 - i
        for col, char in enumerate(line):
            if char == '#':
                bb = set_bit(bb, row, col)
    return bb


b_strs = [
    '#.###',
    '.##.#',
    '##.##',
    '.#.#.',
    '.##.#',
]
bb_std = make_from_strs(b_strs)


# bb_sq_2 = make_square_board(2)
# bb_sq_3 = make_square_board(3)
# bb_sq_4 = make_square_board(4)
# bb_sq_5 = make_square_board(5)
# N_HITS_2 = find_overlaps(bb_sq_2, bb_std)
# N_HITS_3 = find_overlaps(bb_sq_3, bb_std)
# N_HITS_4 = find_overlaps(bb_sq_4, bb_std)
# N_HITS_5 = find_overlaps(bb_sq_5, bb_std)
# print(f"Total number of hits = {N_HITS_2 + N_HITS_3 + N_HITS_4 + N_HITS_5}")