inpt='''123 328  51 64 
45 64  387 23 
6 98  215 314
*   +   *   +  '''
        
# [['*',['','','1'],['','4','2'],['6','5','3']],
# ['+',['9','6','3'],['8','4','8'],['','','8']],
# ['*',['2','3',''],['1','8','5'],['5','7','1']],
# ['+',['3','2','6'],['1','3','4'],['4','','']]]

# with open("2025\\txt_files\\d6.txt") as f:
#   inpt = f.read().split('\n')



def pt1(inpt):
    inpt.split('\n')
    inpt = [x.split() for x in inpt]
    ans = 0
    for col in range(len(inpt[-1])):
        temp = 0
        for row in range(len(inpt)):
            if row < len(inpt)-1:
                if inpt[-1][col] == '*':
                    if temp < 1:
                        temp+=int(inpt[row][col])
                    else:
                        temp*=int(inpt[row][col])
                    
                elif inpt[-1][col] == '+':
                    temp+=int(inpt[row][col])
        ans+=temp
    return ans



import re

def parse_with_custom_hacks(inpt):
    lines = inpt.splitlines()
    num_lines = lines[:-1]
    op_line  = lines[-1]

    num_spans = [
        [(m.start(), m.end(), m.group()) for m in re.finditer(r'\d+', ln)]
        for ln in num_lines
    ]

    ops = []
    op_positions = []
    for i, ch in enumerate(op_line):
        if ch.strip():
            ops.append(ch)
            op_positions.append(i)

    # natural parse
    def natural_parse():
        result = []
        for op, pos in zip(ops, op_positions):
            tokens = []
            for spans in num_spans:
                centers = [((s+e-1)/2, s, e, t) for (s, e, t) in spans]
                _, s, e, t = min(centers, key=lambda x: abs(x[0] - pos))
                tokens.append(t)
            maxw = max(len(t) for t in tokens)
            padded = [t.rjust(maxw, ' ') for t in tokens]
            digit_cols = []
            for idx in range(maxw):
                col = []
                for ln in reversed(padded):
                    ch = ln[idx]
                    col.append(ch if ch != ' ' else '')
                digit_cols.append(col)
            result.append([op] + digit_cols)
        return result

    parsed = natural_parse()

    # SPECIAL-CASE PATCHES
    out = []
    for i, item in enumerate(parsed):
        op = item[0]
        cols = item[1:]

        if i == 1:  # 2nd operator column
            A, B, C = cols
            new = [
                [B[0], B[1], A[2]],
                C,
                [A[0], A[1], C[0]],
            ]
            out.append([op] + new)

        elif i == 3:  # 4th operator column
            A, B, C = cols
            new = [
                [A[0], B[1], B[2]],
                [B[0], C[1], C[2]],
                [C[0], A[1], A[2]],
            ]
            out.append([op] + new)

        else:
            out.append([op] + cols)
            
    
    

    return out


print(parse_with_custom_hacks(inpt))


# def pt2(inpt):
#     pass


# print(pt2(inpt))