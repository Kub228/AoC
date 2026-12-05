with open("2026\day4\day4.txt") as f:
    bars=f.read().splitlines()

# bars='''rgbrgbrgbr
# ?rv
# o??v???y
# ??bg?v??
# ??b?????
# ???'''.split()

def part1():
    ans = 0
    for bar in bars:
        l = 1

        temp = {}
        for idx, char in enumerate(bar):
            if char != '?':
                temp[idx] = char

        colors = set()
        for i in temp:
            colors.add(temp[i])

        while True:
            conflict = False

            colr_sets = {i: set() for i in colors}
            for i in colr_sets:
                for j in temp:
                    if temp[j] == i:
                        colr_sets[i].add(j % l)

            holder_set = set()
            for i in colr_sets:
                if holder_set & colr_sets[i] != set():
                    conflict = True
                    break

                holder_set |= colr_sets[i]

            if conflict == True:
                l += 1

            else:
                break
        ans+=l

    print('Pt1:',ans)

def part2():
    bar=''.join(bars)
    ans = 1
    
    temp = {}
    for idx, char in enumerate(bar):
        if char != '?':
            temp[idx] = char
    
    colors = set()
    for i in temp:
        colors.add(temp[i])
    
    while True:
        conflict = False
    
        colr_sets = {i: set() for i in colors}
        for i in colr_sets:
            for j in temp:
                if temp[j] == i:
                    colr_sets[i].add(j % ans)
    
        holder_set = set()
        for i in colr_sets:
            if holder_set & colr_sets[i] != set():
                conflict = True
                break
    
            holder_set |= colr_sets[i]
    
        if conflict == True:
            ans += 1
    
        else:
            break

    print('Pt2:',ans)



part1()
part2()