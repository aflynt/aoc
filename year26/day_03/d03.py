
import time


fname = 'grid.txt'

with open(fname, 'r') as f:
    lines = f.readlines()

b_strs = [L.rstrip() for L in lines]

start = time.perf_counter()
# create set from # chars
N = len(b_strs[0])
tree_set = set()
for i, line in enumerate(b_strs):
    row = N - i - 1
    for col, char in enumerate(line):
        if char == '#':
            tree_set.add((row,col))

SQ_COUNT = 0
ROT_COUNT = 0
for p_0 in tree_set:
    for p_1 in tree_set:
        p_0_r,p_0_c = p_0
        p_1_r,p_1_c = p_1
        # assume p_0 is bot_left point
        # assume p_1 is bot_right point
        is_valid_base_leg = (p_1_r == p_0_r) and (p_1_c > p_0_c)
        is_valid_rot_leg  = (p_1_c > p_0_c) and (p_1_r < p_0_r)
        if is_valid_base_leg:
            # build required p2, p3 square end points
            ds = p_1_c - p_0_c # leg length
            p_2_c = p_1_c
            p_2_r = p_1_r + ds
            p_3_c = p_0_c
            p_3_r = p_2_r
            is_valid_p2 = (p_2_r,p_2_c) in tree_set
            is_valid_p3 = (p_3_r,p_3_c) in tree_set
            if is_valid_p2 and is_valid_p3:
                SQ_COUNT += 1
        elif is_valid_rot_leg:
            # build required p2, p3 square end points
            dc = abs(p_1_c - p_0_c)
            dr = abs(p_1_r - p_0_r)
            p_2_c = p_1_c + dr
            p_2_r = p_1_r + dc
            p_3_c = p_0_c + dr
            p_3_r = p_0_r + dc
            is_valid_p2 = (p_2_r,p_2_c) in tree_set
            is_valid_p3 = (p_3_r,p_3_c) in tree_set
            if is_valid_p2 and is_valid_p3:
                ROT_COUNT += 1
            

TOTAL_COUNT = SQ_COUNT + ROT_COUNT

elapsed = time.perf_counter() - start
print(f"std squares: {SQ_COUNT}")
print(f"rot squares: {ROT_COUNT}")
print(f"tot squares: {TOTAL_COUNT}")
print(f"Elapsed: {elapsed* 1000:.3f} ms")