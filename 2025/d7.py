import pprint
inpt='''.......S.......
        ...............
        .......^.......
        ...............
        ......^.^......
        ...............
        .....^.^.^.....
        ...............
        ....^.^...^....
        ...............
        ...^.^...^.^...
        ...............
        ..^...^.....^..
        ...............
        .^.^.^.^.^...^.
        ...............'''

inpt = inpt.split()

inpt = [list(x) for x in inpt]

pprint.pprint(inpt)

start = inpt[0].index('S')

visited = []

i = 0
j = start
temp = None
while i<len(inpt):
    if inpt[i][j] not in ['S','^']:
        inpt[i][j] = '|'
    if inpt[i][j] == '^' and (i,j) not in visited:
        visited.append((i,j))
        j += 1
        inpt[i][j] = '|'
    
    elif inpt[i][j] == '^' and (i,j) in visited:
        j -= 1
        inpt[i][j] = '|'

    if i==len(inpt)-1:
        i = 0
        j = start
        if temp != len(visited):
            temp = len(visited)
        else:
            break
    
    pprint.pprint(inpt)
    i += 1

print(len(visited))