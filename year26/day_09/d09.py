from daylib import *

fnames = [
    "in01.txt",
    "exs.txt",
    "ex01.txt",
    ]

G = load_grid(fnames[-1])

# count nchars is good loop
nchars = count_Glen(G)

# do the base solve with base rules
G = go_solve(G)

# report base solution
print_grid(G)

# get loop status
LS = get_loop_status(G, nchars)
print(f"LoopStatus: {LS.name}")

# while LS != LoopStatus.GOOD:

#     # try to add a pipe
#     # get next dot_rc
#     dot_rc = get_next_dot_rc(G)
#     print(f"next dot_rc = {dot_rc}")

#     # get dot_options




# total = calc_print_cost(G)
# print(f"total = {total}")