def code_process(code):
    mode = 0
    ret = ''

    for idx, ch in enumerate(code):
        if ch == '1':
            mode = 1 - mode
        else:
            if mode == 0 and idx % 2 == 0: 
                ret += ch
            elif mode == 1 and idx %2  == 1:
                ret += ch
    
    return ret if ret else 'EMPTY'

print(code_process("abc1abc1abc"))

def sum_specific_sequence(a, d, included):
    result = 0
    for i, flag in enumerate(included):
        tern = a + d * i
        if flag:
            result += tern
    return result

print(sum_specific_sequence(3, 4, [True, False, False, True, True]))
print(sum_specific_sequence(7, 1, [False, False, False, True, False, False, False]))

def dice_game(a, b, c):
    x, y, z = sorted([a, b, c])
    
    i1 = x + y + z
    i2 = x*x + y*y + z*z
    i3 = x*x*x + y*y*y + z*z*z
    
    if x != y and y != z:
        return i1
    if a == b == c:
        return i1 * i2 * i3
    return i1 * i2

print(dice_game(2, 6, 1))
print(dice_game(5, 3, 3))
print(dice_game(4, 4, 4))

def ele_sum_multiply(num_list):
    s = sum(num_list)
    m = 1
    for num in num_list:
        m *= num
    return 1 if m < s**2 else 0

print(ele_sum_multiply([3, 4, 5, 2, 1]))
print(ele_sum_multiply([5, 7, 8, 3]))

def concate_num(num_list):
    odd = []
    even = []
    for num in num_list:
        if num % 2 == 1: odd.append(str(num))
        else: even.append(str(num))
    return int(''.join(odd)) + int(''.join(even))

print(concate_num([3, 4, 5, 2, 1]))
print(concate_num([5, 7, 8, 3]))