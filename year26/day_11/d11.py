from enum import Enum
import numpy as np
import matplotlib.pyplot as plt

def undo_sub(anp, x, _):
    an = x - anp
    return an

def undo_add(anp, x, _):
    an = anp - x
    return an

def do_cond_gt_add(an, x, y):

    anp = an
    if an > y:
        anp = an + x

    return anp

def undo_cond_gt_add(anp, x, y):
    an = anp - x

    if anp - x <= y:
        an = anp

    return an


class InsType(Enum):
    ADD = 0
    SUB = 1
    COND_GT_ADD = 2
    COND_LT_ADD = 3
    COND_GT_SUB = 4
    COND_LT_SUB = 5
    IDK = 6

def get_input(fname:str) -> list[str]:
    lines = []

    with open(fname, "r") as f:
        lines = f.readlines()
        lines = [line.strip() for line in lines]

    return lines

def get_type(istr):
    xs = istr.split(" ")
    len_vals = len(xs)
    
    has_plus  = " + " in istr
    has_minus = " - " in istr
    has_gt = ">"in istr
    has_lt = "<"in istr

    OP_TYPE = InsType.IDK
    xy = (0,0)

    if   has_plus  and len_vals == 5: OP_TYPE = InsType.ADD
    elif has_minus and len_vals == 5: OP_TYPE = InsType.SUB
    elif has_gt and has_plus  : OP_TYPE = InsType.COND_GT_ADD
    elif has_lt and has_plus  : OP_TYPE = InsType.COND_LT_ADD
    elif has_gt and has_minus : OP_TYPE = InsType.COND_GT_SUB
    elif has_lt and has_minus : OP_TYPE = InsType.COND_LT_SUB

    match OP_TYPE:
        case InsType.ADD: 
            xy = (xs[4],0)
        case InsType.SUB: 
            xy = (xs[2],0)
        case InsType.COND_GT_ADD:
            xy = (xs[4],xs[-1])
        case InsType.COND_LT_ADD:
            xy = (xs[4],xs[-1])
        case InsType.COND_GT_SUB:
            xy = (xs[2],xs[-1])
        case InsType.COND_LT_SUB:
            xy = (xs[2],xs[-1])

    xy = int(xy[0]),int(xy[1])

    return OP_TYPE,xy

def apply_op(optype:InsType, xy:tuple[int,int], acc:int):
    x,y = xy

    match optype:
        case InsType.ADD: 
            acc += x
        case InsType.SUB: 
            acc = x - acc
        case InsType.COND_GT_ADD:
            # if acc > y:
            #     acc += x
            acc = do_cond_gt_add(acc, x, y)
        case InsType.COND_LT_ADD:
            if acc < y:
                acc += x
        case InsType.COND_GT_SUB:
            if acc > y:
                acc = x - acc
        case InsType.COND_LT_SUB:
            if acc < y:
                acc = x - acc
    return acc

fnames = ["in01.txt", "ex01.txt"]

instrs = get_input(fnames[1])

def p1():
    acc = 2026
    for istr in instrs:

        OPTY,xy = get_type(istr)
        acc = apply_op(OPTY, xy, acc)

        print(f"{istr:30s} -> {OPTY.name:12s} -> acc: {acc}")

    print(f"{acc}")
p1()

def f(xID):
    for istr in instrs:

        OPTY,xy = get_type(istr)
        xID = apply_op(OPTY, xy, xID)
    return xID

def p2():

    # val = 4000
    # xs = np.arange(-val, val+1)
    # xlo = int(-3.22e13)
    # xhi = int(11.52e13)
    # n = int(1e6)
    xlo = 400
    xhi = 1000
    n = xhi-xlo

    xs = np.linspace(xlo, xhi, n,dtype=int)
    ys = np.array([f(x)-2026 for x in xs], dtype=int)

    indices = np.where(ys == 0)[0]
    h = len(indices)
    hr = h/n
    ntotal = xhi - xlo
    h_est = hr*ntotal 
    print(f"count = {h} h/n = {hr} for n = {n} h_est = {h_est}")

    plt.plot(xs,ys, "-", color="m", marker = "o", ms=4)
    # plt.savefig(f"{str(val)}.png", dpi=300, bbox_inches="tight")
    plt.show()

#p2()



def p2_alt():
    # reverse each instruction
    # start with acc = 2026
    acc = 2026
    vas = [(acc,acc)] # valid A's

    # xlo = 400
    # xhi = 510
    # n = xhi-xlo

    # xs = np.linspace(xlo, xhi, n,dtype=int)
    print(f"inital vas: {vas}")
    
    for istr in reversed(instrs):

        OPTY,xy = get_type(istr)
        x,y = xy

        if OPTY == InsType.ADD:
            new_vas = []
            for anp_lo,anp_hi in vas:
                an_lo = undo_add(anp_lo, x, 0)
                an_hi = undo_add(anp_hi, x, 0)
                new_vas.append((an_lo,an_hi))
            vas = new_vas
            print(f"{OPTY} xy: {xy} UNADD -> {vas}")
        elif OPTY == InsType.SUB:
            new_vas = []
            for anp_lo,anp_hi in vas:
                an_lo = undo_sub(anp_lo, x, 0 )
                an_hi = undo_sub(anp_hi, x, 0 )
                new_vas.append((an_lo,an_hi))
            vas = new_vas
            print(f"{OPTY} xy: {xy} UNSUB -> {vas}")
        elif OPTY == InsType.COND_GT_ADD:
            new_vas = []
            for anp_lo,anp_hi in vas:
                an_lo = undo_sub(anp_lo, x, 0 )
                an_hi = undo_sub(anp_hi, x, 0 )
                new_vas.append((an_lo,an_hi))
            vas = new_vas
            print(f"{OPTY} xy: {xy} UNSUB -> {vas}")

        else:
            print(f"{OPTY} xy: {xy} -> {vas}")
            # elif 
        # case InsType.COND_GT_ADD:
        #     if acc > y:
        #         acc += x
        # case InsType.COND_LT_ADD:
        #     if acc < y:
        #         acc += x
        # case InsType.COND_GT_SUB:
        #     if acc > y:
        #         acc = x - acc
        # case InsType.COND_LT_SUB:
        #     if acc < y:
        #         acc = x - acc
p2_alt()


