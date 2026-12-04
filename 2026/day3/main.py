with open("day3\\day3.txt") as f:
  s=[[i for i in x.strip('\n')] for x in f.readlines()]



# s='''#.#.#
# .....
# #.#.#
# .....
# #.#.#'''.split()

s=[[i for i in x] for x in s]

def part1():
    ans=0
    x,y=0,0
    while y < len(s) - 1:
        d=1
        if s[y][x]=='#':
            while (x+d)<len(s[0]) and (y+d)<len(s):
                if s[y+d][x]==s[y][x+d]==s[y+d][x+d]=='#':
                    ans+=1
                d+=1
            d=0
        x+=1
        if x==len(s[0])-1:
            x=0
            y+=1
    print('Pt1:',ans)

def part2():
    ans=0
    x,y=0,0
    while y < len(s) - 1:
        d=1
        
        while (x+d)<len(s[0]) and (y+d)<len(s):
            for k in range(d):
                if s[y][x + k] == s[y + k][x + d] == s[y + d][x + d - k] == s[y + d - k][x] == '#':
                    ans+=1
            d+=1
        d=0
        x+=1
        if x==len(s[0])-1:
            x=0
            y+=1
    print('Pt2:',ans)

part1()
part2()