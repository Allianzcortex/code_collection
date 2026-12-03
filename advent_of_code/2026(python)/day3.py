
def is_valid(input_,i,j):
    row,column = len(input_),len(input_[0])
    if i<0 or i>row-1 or j<0 or j>column-1 or input_[i][j]!='#':
        print(f"{i}:{j}:False")
        return False
    return True

def solve_day3_part1(input_):
    row,column = len(input_),len(input_[0])
    res = 0
    for i in range(row):
        for j in range(column):
            if input_[i][j]=='.':
                continue
            if input_[i][j]=='#':
                # find all # in same row
                for k in range(column-j):
                    gap = k+1
                    if is_valid(input_,i,j+gap) and is_valid(input_,i+gap,j) and is_valid(input_,i+gap,j+gap):
                        res += 1

    return res

def solve_day3_part2(input_):
    row,column = len(input_),len(input_[0])
    res = 0
    for i in range(row):
        for j in range(column):
            if input_[i][j]=='.':
                continue
            if input_[i][j]=='#':
                # find all # in its left-bottom
                for k in range(i,row):
                    for l in range(0,j):
                        if input_[k][l]=='#':
                            gap_row = k-i
                            gap_column = j-l
                            # check right top and right bottom points
                            if is_valid(input_,i+gap_column,j+gap_row) and is_valid(input_,k+gap_column,l+gap_row):
                                res += 1

    return res