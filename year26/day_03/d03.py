from bitboard import BitboardNxN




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


fname = 'grid.txt'

with open(fname, 'r') as f:
    lines = f.readlines()

b_strs = [L.rstrip() for L in lines]

NN = len(b_strs[0])
grid = BitboardNxN(NN)
bb_std = make_from_strs(b_strs)

brep = grid.format_board(bb_std)
print(f" bb_std = ")
print(brep)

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