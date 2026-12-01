from collections import Counter

# load file
def load_file(file_path):
    with open(file_path, 'r') as file:
        data = file.readlines()
        data = [int(line.strip()) for line in data]
        counts = Counter(data)
    return counts

def get_list_product(lst):
    product = 1
    for _, k in lst:
        product *= k
    return product

#file_path = 'ex01.txt'
file_path = 'in01.txt'

counts = load_file(file_path)

list_pairs = [(v, k) for k, v in counts.items()]

SL = sorted(list_pairs, reverse=True)

SL_1 = SL[:3]
SL_2 = SL[-3:]

prod_1 = get_list_product(SL_1)
prod_2 = get_list_product(SL_2)

print(f"Product of the 3 largest counts:  {prod_1}")
print(f"Product of the 3 smallest counts: {prod_2}")
