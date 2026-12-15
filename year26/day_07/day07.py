
'''
X is at 123,456 means that location X is at coordinates 123,456.
Y is -2,+8 from X means that location Y's coordinates can be found by starting at location X 
and then going -2,+8 from there. 
(So, if X were at 123,456, then Y would be at 121,464.)
Z is between X and Y means that location Z is exactly halfway 
between locations X and Y. 
(So, if X were at 123,456 and Y were at 121,464, then Z would be at 122,460.)
'''



def mk_point(spec_str):
    # build (name, state, D1, D2)
    if "at" in spec_str:
        name,xy = spec_str.split(" is at ")
        x,y = xy.split(",")
        x = int(x)
        y = int(y)
        dx = 0
        dy = 0
        o1 = ""
        o2 = ""
        state = "at"
        return (name, state, x, y, dx, dy, o1, o2)
    elif "from" in spec_str:
        #p2 = Point('Y is -2,+8 from X')
        name,rest = spec_str.split(" is ")
        vals,oname1 = rest.split(" from ")
        vals = vals.strip()
        dx,dy = vals.split(",")
        dx = int(dx)
        dy = int(dy)
        state = "to"
        return (name, state, 0, 0, dx, dy, oname1, "")
    else:
        # Z is between X and Y
        name,rest = spec_str.split(" is between ")
        state = "sp"
        A,B = rest.split(" and ")
        x  = 0
        y  = 0
        dx = 0
        dy = 0
        o1 = A
        o2 = B
        return (name, state, x, y, dx, dy, A, B)

nodes = []

# ->  means that location X is at coordinates 123,456.
# p1 = mk_point('X is at 123,456')
# p2 = mk_point('Y is -2,+8 from X')
# p3 = mk_point("Z is between X and Y")

lines = []
with open("in.txt", "r") as f:
    lines = f.readlines()
    lines = [line.strip() for line in lines]

pt_list = []
for line in lines:
    p = mk_point(line)
    pt_list.append(p)

pt_map = {}
for pt in pt_list:
    name,state,x,y,dx,dy,A,B = pt
    pt_map[name] = (state,x,y,dx,dy,A,B)


# for k,v in pt_map.items():
#     print(f"{k} -> {v}")



def get_pos(node_name:str):
    # find node_name in pt_map
    vals = pt_map[node_name]
    (state,x,y,dx,dy,A,B) = vals
    if A == "X" or B == "X":
        print(f" X! {node_name} -> {vals}")
    if state == "sp":
        # between A and B
        Ax,Ay = get_pos(A)
        Bx,By = get_pos(B)
        x = (Ax+Bx)//2
        y = (Ay+By)//2
        return (x,y)
    elif state == "at":
        return (x,y)
    elif state == "to":
        Ax,Ay = get_pos(A)
        x = (Ax + dx)
        y = (Ay + dy)
        return (x,y)

    return (0,0)

x,y = get_pos("SHOVEL")
#x,y = get_pos("PWP")
print(f"{x},{y}")