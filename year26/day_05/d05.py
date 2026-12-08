import re
from enum import Enum
from itertools import product

class Button(Enum):
    NUM    = 1
    MULT   = 2
    DIV    = 3
    REPLACE = 4
    OCT    = 5
    BKSP   = 6
    IDK    = 7

def get_btn_type(btn_str:str):

    # strip brackets
    btn_str = btn_str.replace('*','M')
    btn_str = btn_str.replace(r'/','D')
    btn_str = btn_str.replace('-','S')
    is_num  = re.fullmatch(r'[0-9]+', btn_str)
    is_mult = re.fullmatch(r'M[0-9]+', btn_str)
    is_div  = re.fullmatch(r'D[0-9]+', btn_str)
    is_repl = re.fullmatch(r'[0-9]+S>[0-9]+', btn_str)
    is_oct  = re.fullmatch(r'oct', btn_str)
    is_bksp = re.fullmatch(r"bksp", btn_str)
    if is_num: return Button.NUM
    elif is_mult: return Button.MULT
    elif is_div: return Button.DIV
    elif is_repl: return Button.REPLACE
    elif is_oct: return Button.OCT
    elif is_bksp: return Button.BKSP
    return Button.IDK



def press_btn_num(b:str, display:str):
    '''
    [A]: When pressed, appends A to the displayed value.
    (If the displayed value was 0, it is replaced with A instead.)
    So, if the screen currently shows 0, 
    pushing [3] once would change the value to 3, 
    and pushing it a second time would change the value to 33.
    # b: A
    '''
    # covert display to int
    if int(display) == 0:
        display = b
    else:
        # append A to displayed_value
        display = ''.join([display, b])
    return display


def press_btn_mult(b:str, display:str):
    '''
    [*A]: When pressed, multiplies the displayed value by A. 
    If the screen currently shows 0, 
      pushing [*11] once would leave the value as 0; 
    if the screen currently shows 123, 
      pushing [*11] would change the value to 1353.
    '''
    A = int(b.strip('*'))
    if int(display) == 0:
       return display
    dval = int(display)
    dval *= A
    return f'{dval}'

def press_btn_div(b:str, display:str):
    '''
    [/A]: 
    When pressed, divides the displayed value by A, rounded down.
    If the screen currently shows 118, 
    pushing [/7] would change the value to 16; 
    pushing [/7] again would change the value to 2.
    '''
    A = int(b.strip('/'))
    if int(display) == 0:
       return display
    return f'{int(display)//A}'

def press_btn_repl(b:str, display:str):
    '''
    [A->B]: When pressed, 
    replaces all instances of A in the displayed value with B. 
    If the screen currently shows 101, 
    pushing [1->8] 
    would change the value to 808. 
    If the screen currently shows 0, 
    pushing [0->8] would change the value to 8.
    '''
    A,B = b.split('->')
    display = display.replace(A, B)
    return display

def press_btn_oct(_:str, display:str):
    '''
    [oct]: When pressed, 
    replaces the displayed value with the digits of its octal representation. 
    If the screen currently shows 123, 
    pushing [oct] would change the value to 173; 
    pushing [oct] a second time would change the value to 255.
    '''
    dval = int(display)
    octal_str = f"{dval:o}"
    return octal_str

def press_btn_bksp(b:str, display:str):
    '''
    [bksp]: When pressed, 
    removes the rightmost digit of the displayed value. 

    If the displayed value only had one digit, 
    the value becomes 0 instead.

    If the screen currently shows 26, 
      pushing [bksp] would change the value to 2; 
      pushing [bksp] a second time would change the value to 0, 
      and pushing [bksp] again would leave the value as 0.
    '''
    len_display = len(display)
    if len_display == 1:
        return '0'
    else:
        return display[:-1]


def get_combinations_up_to_3(elements):
    result = []
    # Loop through lengths 0, 1, 2, and 3 (or up to len(elements) if smaller than 3)
    max_size = min(3, len(elements))
    for r in range(max_size + 1):
        result.extend(product(elements, repeat=r))
    return result

def run(bcombo):
    display = '0'
    for b in bcombo:
        btype = get_btn_type(b)
        #print(f"before_disp: {display:3s}")
        match btype:
            case Button.NUM:
                display = press_btn_num(b, display)
            case Button.MULT:
                display = press_btn_mult(b, display)
            case Button.DIV:
                display = press_btn_div(b, display)
            case Button.REPLACE:
                display = press_btn_repl(b, display)
            case Button.OCT  :
                display = press_btn_oct(b, display)
            case Button.BKSP :
                display = press_btn_bksp(b, display)
            case Button.IDK  :
                pass
        #print(f"b: {b:5s} bty: {btype:12s} -> {display:3s}")
    dval = int(display)
    return dval


#line = '[9] [*9] [/2] [1->9] [oct] [bksp]'
#line = '[118] [/7] [/7]'
#line = '[101] [1->8] [/808] [/2] [0->8]'
#line = '[123] [oct] [oct]'
#line = '[26] [*9] [/2] [bksp]'
#line = '[9] [*9] [/2] [1->9] [oct] [bksp]'
line = '[5] [*7] [*6] [1->9] [oct] [bksp] [9] [/2] [0->8]'

bs = line.split(' ')
bs = [b.strip('[]') for b in bs]

b_combos = get_combinations_up_to_3(bs)


seen = set()

good_vals = []

for bc in b_combos:
    val = run(bc)
    if val not in seen:
        seen.add(val)
        good_vals.append((val, bc))

for v,bc in sorted(good_vals):
    print(f"{v:3d} -> {bc}")
print(f"total = {sum(seen)}")
