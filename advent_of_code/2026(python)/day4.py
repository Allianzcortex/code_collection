
def is_match(sub, line):
    pattern = list(sub)

    for i, c in enumerate(line):
        pos = i % len(sub)

        if c == '?':
            continue

        if pattern[pos] == '?':
            pattern[pos] = c
        elif pattern[pos] != c:
            return False

    return True

def solve_day4_part1(input_):
    res = 0
    for line in input_:
        distance = len(line)
        for gap in range(1,len(line)+1):
            if is_match(line[:gap],line[gap:]):
                distance = gap
                break

        print(line)
        print(distance)
        res += distance

    return res

def solve_day4_part2(input_):
    input_ = ["".join(x for x in input_)]
    return solve_day4_part1(input_)
