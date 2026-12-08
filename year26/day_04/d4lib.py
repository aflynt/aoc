import re
cs = list('roygbv')

def extendn(ins:str, n:int) -> str:
    '''
    extend given string up to n characters long by wrapping around
    '''
    chars = []
    og_len = len(ins)
    for i in range(n):
        c = ins[i%og_len]
        chars.append(c)
    return ''.join(chars)

def check_match(ins:str, barcode:str) -> bool:

    eins = extendn(ins, len(barcode))
    barcode = barcode.replace('?', '.')
    res = re.fullmatch(barcode, eins, flags=0)
    is_match = res != None
    return is_match

def read_file(fname:str) -> list[str]:
    with open(fname, 'r') as f:
        lines = f.readlines()

    lines = [line.rstrip() for line in lines]
    return lines

def check_len_1(barcode:str) -> bool:
    global cs
    for c1 in cs:
        ok = check_match(c1, barcode)
        if ok: 
          return True
    return False

def check_len_2(barcode:str) -> bool:
    global cs
    for c1 in cs:
        for c2 in cs:
            ok = check_match(''.join([c1,c2]), barcode)
            if ok: 
                return True
    return False

def check_len_3(barcode:str) -> bool:
    global cs
    for c1 in cs:
        for c2 in cs:
            for c3 in cs:
                ok = check_match(''.join([c1,c2,c3]), barcode)
                if ok: 
                    return True
    return False

def check_len_4(barcode:str) -> bool:
    global cs
    for c1 in cs:
        for c2 in cs:
            for c3 in cs:
                for c4 in cs:
                    ok = check_match(''.join([c1,c2,c3,c4]), barcode)
                    if ok: 
                        return True
    return False

def check_len_5(barcode:str) -> bool:
    global cs
    for c1 in cs:
        for c2 in cs:
            for c3 in cs:
                for c4 in cs:
                    for c5 in cs:
                        ok = check_match(''.join([c1,c2,c3,c4,c5]), barcode)
                        if ok: 
                            return True
    return False

def check_len_6(barcode:str) -> bool:
    global cs
    for c1 in cs:
        for c2 in cs:
            for c3 in cs:
                for c4 in cs:
                    for c5 in cs:
                        for c6 in cs:
                            ok = check_match(''.join([c1,c2,c3,c4,c5,c6]), barcode)
                            if ok: 
                                return True
    return False

def check_len_7(barcode:str) -> bool:
    global cs
    for c1 in cs:
        for c2 in cs:
            for c3 in cs:
                for c4 in cs:
                    for c5 in cs:
                        for c6 in cs:
                            for c7 in cs:
                                ok = check_match(''.join([c1,c2,c3,c4,c5,c6,c7]), barcode)
                                if ok: 
                                    return True
    return False

# def get_len(barcode:str) -> int:
#     # try all 3 length strs
#     if check_len_1(barcode):
#         return 1
#     elif check_len_2(barcode):
#         return 2
#     elif check_len_3(barcode):
#         return 3
#     elif check_len_4(barcode):
#         return 4
#     elif check_len_5(barcode):
#         return 5
#     elif check_len_6(barcode):
#         return 6
#     elif check_len_7(barcode):
#         return 7
#     return 8

# from itertools import product

# def check_len(barcode: str, length: int) -> bool:
#     return any(
#         check_match(''.join(combo), barcode)
#         for combo in product(cs, repeat=length)
#     )

# def get_len(barcode: str, max_len: int = 7) -> int:
#     for length in range(1, max_len + 1):
#         if check_len(barcode, length):
#             return length
#     return max_len + 1

def can_have_period(barcode: str, period: int, valid_chars: set[str]) -> bool:
    for offset in range(period):
        required_char = None
        for i in range(offset, len(barcode), period):
            ch = barcode[i]
            if ch == '?':
                continue
            if ch not in valid_chars:
                return False
            if required_char is None:
                required_char = ch
            elif ch != required_char:
                return False
    return True

def get_len(barcode: str, max_len: int = 7) -> int:
    valid_chars = set(cs)
    if not valid_chars:
        return max_len + 1
    
    # Note: If a barcode is all '?', period 1 immediately succeeds
    for length in range(1, max_len + 1):
        if can_have_period(barcode, length, valid_chars):
            return length
            
    return max_len + 1