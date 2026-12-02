from collections import Counter

def find_distance(a,b):
    """
    given char a,b find distance
    its always a sequence with roygbvroygbv
    so distance of : r and o is 1
    r and y is 2
    """
    sequences = "roygbvroygbv"
    d1 = d2 = sequences.find(a)
    for i in range(d2+1,len(sequences)):
        d2 += 1
        if sequences[i]==b:
            break

    return d2 - d1

def solve_day2_part1(input_):
    res = 0
    all_seq = 'r'+input_
    for i in range(len(all_seq)-1):
        res += find_distance(all_seq[i],all_seq[i+1])

    return res

def find_next_optimum_ch(a):
    """
    given ch a, find next char giving longest distance
    eg give r, return a list of optimum chs
    """
    sequences = "roygbvroygbv"
    rindex = sequences.rfind(a)
    return sequences[rindex:rindex-6:-1]


def solve_day2_part2(input_):
    c = Counter(input_)
    res = 0
    start_ch = 'r'
    while True:
        next_list = find_next_optimum_ch(start_ch)
        is_found = False
        for ch in next_list:
            if c[ch]>0:
                is_found = True
                res += find_distance(start_ch,ch)
                c[ch]-=1
                start_ch = ch
                break
        if not is_found:
            # we cang find any chars
            break

    return res
