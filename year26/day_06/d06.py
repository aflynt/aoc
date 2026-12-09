import graphviz

fname = 'in.txt'

lines = []

with open(fname, 'r') as f:
    lines = f.readlines()
    lines = [line.strip() for line in lines]

dot = graphviz.Graph('G', 
    engine='neato',)
    # graph_attr={'splines':'true'},
    # node_attr={'shape': 'point'})

#                     graph_attr={'layout':'neato'})



# lines = [
# '7-8',
# '6-9,8',
# '1-4,6',
# '5-7,6,2',
# '9-2,4',
# '3-1',
# '8-3',
# ]

G = {}

for line in lines:
    from_node,others = line.split('-')
    olist = others.split(",")
    G[from_node] = olist

# generate all nodes
ns = set()
for k,v in G.items():
    # print(f'{k} -> {v}')
    ns.add(k)
    for vi in v:
        ns.add(vi)

ncs = {
    '1': 'red',
    '2': 'green',
    '3': 'blue',
    '2026': 'yellow',
}

for n in ns:
    if n in ncs.keys():
        fc = ncs[n]
        dot.node(n,n, style='filled', fillcolor=fc, fontcolor='white')
    dot.node(n,n)

# generate all edges
for k,v in G.items():
    for vi in v:
        dot.edge(vi,k)
# dot.edge('B','L', constraint='false')

dot.format = 'svg'
dot.render('g.svg')
# dot.render('gb.pdf')