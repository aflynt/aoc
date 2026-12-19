from enum import Enum

# # is an obstruction; no traces can pass through this tile.
# . is a damaged trace. A trace clearly was supposed to be here, but you can't tell what shape it needs to be.
# | is a vertical trace. It connects to the tiles above and below it.
# - is a horizontal trace. It connects to its left and right.
# corner-shaped traces:
  # F connects to the tile below it and the tile to the right.
  # 7 connects to the tile below it and the tile to the left.
  # L connects to the tile above it and the tile to the right.
  # J connects to the tile above it and the tile to the left.

# FX = U+256D
# 7 = U+256E
# J = U+256F
# L = U+2570
# - = U+2500
# | = U+2502
#Heavy Sharp	
HF = chr(0x250F) # F = ┏ 
H7 = chr(0x2513) # 7 = ┓ 
HJ = chr(0x251B) # J = ┛ 
HL = chr(0x2517) # L = ┗ 
HH = chr(0x2501) # - = ━ 
HV = chr(0x2503) # | = ┃ 

class LoopStatus(Enum):
    NONE = 0
    GOOD = 1
    BAD  = 2

class Dir(Enum):
    N = 0
    S = 1
    E = 2
    W = 3
    X = 4

char_to_dirs = {
     'F': [Dir.S, Dir.E],
     '7': [Dir.S, Dir.W],
     'J': [Dir.N, Dir.W],
     'L': [Dir.N, Dir.E],
     '-': [Dir.E, Dir.W],
     '|': [Dir.N, Dir.S],
     '#': [],
     '.': []
}

def load_grid(fname:str) ->list[list[str]]:

    with open(fname, "r") as f:
        lines = f.readlines()
        lines = [line.strip() for line in lines]

    # make a grid
    G = [[c for c in line] for line in lines]
    return G



def count_Glen(G):

    nchars = 0
    for r in range(len(G)):
        for c in range(len(G[0])):
            char = G[r][c]
            if char !='#':
                nchars+=1
    return nchars

def get_loop_status(G,nchars:int):
    LS = LoopStatus.NONE

    for r in range(len(G)):
        for c in range(len(G[0])):
            is_loop,lv = find_loop_from_here(G, (r,c))
            if is_loop and lv != nchars:
                LS = LoopStatus.BAD
                break
            elif is_loop and lv == nchars:
                LS = LoopStatus.GOOD
                break
    return LS

def print_grid(G):
    nc = len(G[0])
    nr = len(G)

    for r in range(nr):
        cs = [c for c in G[r]]
        repl_cs = []
        for c in cs:
            repl_c = c
            match c:
                case 'F': repl_c = HF
                case '7': repl_c = H7
                case 'J': repl_c = HJ
                case 'L': repl_c = HL
                case '-': repl_c = HH
                case '|': repl_c = HV
                case _: pass
            repl_cs.append(repl_c)
        cstr = ''.join(repl_cs)
        print(cstr)

def get_grid_char(G,r,c):
    nc = len(G[0])
    nr = len(G)

    char = '#'
    if r < 0 or r >= nr:
            return char
    if c < 0 or c >= nc:
            return char
    return G[r][c]

def find_loop_from_here(G:list[list[str]], start_rc):

    x_rc = start_rc
    r,c = x_rc
    x_char = get_grid_char(G,x_rc[0],x_rc[1])
    x_dirs = char_to_dirs[x_char]
    x_dir = x_dirs[0] if len(x_dirs) > 0 else None
    is_loop = False
    visited = []

    # not even on a path, cant be a loop
    if x_char in ['#', '.']:
        return is_loop,len(visited)

    while True:
        # walk until we come back or dead-end
        # look FWD or BK
        # start walking by first dir
        match x_dir:
            case Dir.N: y_rc = (r-1,c)
            case Dir.S: y_rc = (r+1,c)
            case Dir.E: y_rc = (r,c+1)
            case Dir.W: y_rc = (r,c-1)
            case _: assert False, "not possible x_dir"
        y_char = get_grid_char(G, y_rc[0],y_rc[1])
        if y_rc in visited:
            is_loop = True
            break
        visited.append(y_rc)
        if y_char in ['#', '.']:
            # we are blocked at the end
            is_loop = False
            break
        # find nex dir
        r,c = y_rc
        match (y_char, x_dir):
            case ('F', Dir.W): x_dir = Dir.S
            case ('F', Dir.N): x_dir = Dir.E
            case ('|', Dir.N): x_dir = Dir.N
            case ('|', Dir.S): x_dir = Dir.S
            case ('-', Dir.E): x_dir = Dir.E
            case ('-', Dir.W): x_dir = Dir.W
            case ('L', Dir.S): x_dir = Dir.E
            case ('L', Dir.W): x_dir = Dir.N
            case ('J', Dir.S): x_dir = Dir.W
            case ('J', Dir.E): x_dir = Dir.N
            case ('7', Dir.E): x_dir = Dir.S
            case ('7', Dir.N): x_dir = Dir.W
            case _: assert False, "not possible new x_dir"

    return is_loop, len(visited)

def fill_chars(G:list[list[str]]):
    nc = len(G[0])
    nr = len(G)

    mods = []

    for c in range(nc):
        for r in range(nr):
            r_N = r - 1
            r_S = r + 1
            c_E = c + 1
            c_W = c - 1
            char_E = '#' if c_E >= nc else G[r][c_E]
            char_W = '#' if c_W < 0  else G[r][c_W]
            char_N = '#' if r_N < 0  else G[r_N][ c]
            char_S = '#' if r_S >= nr else G[r_S][ c]
            char_i = G[r][c]
            # char_b = "  "
            # print(f"  : {c_W:2d} {c:2d} {c_E:2d}")
            # print(f"{r_N:2d}:  {char_b:2s} {char_N:2s} {char_b:2s}")
            # print(f"{r  :2d}:  {char_W:2s} {char_i:2s} {char_E:2s}")
            # print(f"{r_S:2d}:  {char_b:2s} {char_S:2s} {char_b:2s}")
            #all_chars = ['#', '.', '-', '|', 'F', '7', 'L', 'J']
            # bound traces
            N_bd = char_N in [     'F', '7', '|']
            S_bd = char_S in [     'L', 'J', '|']
            E_bd = char_E in [     '7', 'J', '-']
            W_bd = char_W in [     'F', 'L', '-']
            # blocked traces
            N_ng = char_N in ['#', '-', 'L', 'J']
            S_ng = char_S in ['#', '-', 'F', '7']
            E_ng = char_E in ['#', '|', 'F', 'L']
            W_ng = char_W in ['#', '|', '7', 'J']
            if char_i == '.':
                # try to find a match
                blkd2_7 = N_ng and E_ng
                blkd2_J = E_ng and S_ng
                blkd2_F = N_ng and W_ng
                blkd2_L = S_ng and W_ng
                blkd2_V = W_ng and E_ng
                blkd2_H = N_ng and S_ng
                bound_V = N_bd and S_bd
                bound_H = E_bd and W_bd
                bound_F = E_bd and S_bd
                bound_L = E_bd and N_bd
                bound_7 = W_bd and S_bd
                bound_J = W_bd and N_bd
                if   blkd2_7 or bound_7:
                    mods.append((r,c,"7"))
                elif blkd2_J or bound_J:
                    mods.append((r,c,"J"))
                elif blkd2_F or bound_F:
                    mods.append((r,c,"F"))
                elif blkd2_L or bound_L:
                    mods.append((r,c,"L"))
                elif blkd2_V or bound_V:
                    mods.append((r,c,"|"))
                elif blkd2_H or bound_H:
                    mods.append((r,c,"-"))

    n_mods = len(mods)
    for mod in mods:
        r,c,ty = mod
        G[r][c] = ty

    return G,n_mods

def calc_print_cost(G):
    nc = len(G[0])
    nr = len(G)

    total = 0

    for c in range(nc):
        for r in range(nr):
            cost = 0
            char_i = G[r][c]
            match char_i:
                case '|': cost = 2
                case '-': cost = 3
                case 'F': cost = 5
                case '7': cost = 7
                case 'L': cost = 11
                case 'J': cost = 13
                case _: cost = 0
            pf = 1+r+c*1000
            cost *= pf
            total += cost
    return total

def go_solve(G):
    G,n_mods = fill_chars(G)
    while n_mods > 0:
        G,n_mods = fill_chars(G)
    return G

def get_next_dot_rc(G):
    nc = len(G[0])
    nr = len(G)

    for r in range(nc):
        for c in range(nr):
            char_i = G[r][c]
            if char_i == ".":
                return (r,c)

def get_dot_options(G, dot_rc):
    pass
