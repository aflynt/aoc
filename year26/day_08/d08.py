
# seed = "abcde"
# pstart = 60
# plen = 8
seed = "smqnhbjc"
pstart = 1531
plen = 16
mc = pstart+plen

xstr = str(seed)

nc = len(xstr)
n = 1

while nc < mc:

    print(f"{n:02d}: {xstr}",end="")
    # extend seed
    # start with nth char
    ystr = xstr[n-1:(n-1)+n]
    yrev = [c for c in reversed(ystr)]
    yrev = ''.join(yrev)
    print(f" ystr = {ystr}, yrev = {yrev}")
    xstr = "".join([xstr, yrev])
    nc = len(xstr)
    n += 1


# pull out password starting at pstart, plen long
pss = xstr[(pstart-1):(pstart-1)+plen]
print(f"pss = {pss}")



