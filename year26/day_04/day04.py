from d4lib import *

fname = 'in.txt'
lines = read_file(fname)



def p1():
    p1_sum = 0
    for i,line in enumerate(lines):
        n = get_len(line, 8)
        p1_sum += n

    print(f"{p1_sum=}")
    
def p2():
    one_line = ''.join(lines)
    p2_sum = get_len(one_line, len(one_line)//2)
    print(f"{p2_sum=}")

p1()
p2()