from daylib import *

fnames = [
    "exs.txt",
    "ex01.txt",
    "ex02.txt",
    "in01.txt",
    "out.md",
    ]

G = load_grid(fnames[-1])

G = convert_unicode_grid(G)
print_grid(G)

def main_solve():
    # count nchars is good loop
    nchars = count_Glen(G)

    # do the base solve with base rules
    G = go_solve(G)

    # report base solution
    print_grid(G)

    # get loop status
    LS = get_loop_status(G, nchars)
    print(f"LoopStatus: {LS.name}")

    pass_rcs = set()

    while LS != LoopStatus.GOOD:

        # try to add a pipe
        # get next dot_rc
        dot_rc = get_next_dot_rc(G, pass_rcs)
        r,c = dot_rc
        assert r >= 0, "bad r,c"
        print(f"next dot_rc = {dot_rc}")

        # get dot_options
        options = get_dot_options(G, dot_rc)
        print(f"options = {options}")

        opt_stats = []

        for opt in options:
            new_G = copy_grid(G)

            # apply option char at this .
            new_G[r][c] = opt
            new_G = go_solve(new_G)
            #print_grid(new_G)
            new_LS = get_loop_status(new_G, nchars)
            opt_stats.append(new_LS)

        good_ops = []
        for opt,stat in zip(options,opt_stats):
            if stat == LoopStatus.GOOD:
                good_ops.append(opt)
            elif stat == LoopStatus.NONE:
                good_ops.append(opt)
            
        print(f"good_options = {good_ops}")
        if len(good_ops) > 1:
            res = get_INSEW(G, dot_rc, True)
            pass_rcs.add((r,c))
        elif len(good_ops) == 1:
            good_char = good_ops[0]
            G[r][c] = good_char
            G = go_solve(G)
            print_grid(G)
        LS = get_loop_status(G, nchars)


total = calc_print_cost(G)
print(f"total = {total}")