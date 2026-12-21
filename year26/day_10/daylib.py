from enum import Enum
from collections import deque

#Heavy Sharp	
HF = chr(0x250F) # F = ┏ 
H7 = chr(0x2513) # 7 = ┓ 
HJ = chr(0x251B) # J = ┛ 
HL = chr(0x2517) # L = ┗ 
HH = chr(0x2501) # - = ━ 
HV = chr(0x2503) # | = ┃ 
BK = chr(0x2588) # # -> BLOCK

class Dir(Enum):
    N = 0
    S = 1
    E = 2
    W = 3
    X = 4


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
                case '#': repl_c = BK
                case _: pass
            repl_cs.append(repl_c)
        cstr = ''.join(repl_cs)
        print(cstr)



def min_steps(grid, start_rc=(0,0)):
    rows, cols = len(grid), len(grid[0])
    #start = next((r, c) for r in range(rows) for c in range(cols) if grid[r][c] == 'S')
    start = start_rc

    queue = deque([(start[0], start[1], 0)])
    visited = {start}
    
    while queue:
        r, c, steps = queue.popleft()
        
        if grid[r][c] == 'S':
            return steps
            
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if (0 <= nr < rows and 0 <= nc < cols and 
                grid[nr][nc] != '#' and (nr, nc) not in visited):
                visited.add((nr, nc))
                queue.append((nr, nc, steps + 1))
                
    return -1  # No valid path