with open("day2\\day2.txt") as f:
  s=[x for x in f.read().strip('\n')]


# s='roygbvroygbvroygbv'
p='roygbv'
field=[x for x in p]
s=[x for x in s]


curr=0
i=0



def part1():
    global curr, i
    ans=0
    
    while i!=len(s):
        target=field.index(s[i])
        if curr==target:
            ans+=6
        else:
            ans+=(target-curr)%6
        curr=target
        i+=1

    print('pt1:',ans)


def part2():
    global curr
    ans=0
    s2 = {x: s.count(x) for x in s}

    while sum(s2.values()) != 0:
        temp_targets = {x: (field.index(x) - curr) % 6 or 6 for x in s2 if s2[x] > 0}
        best_target = max(temp_targets, key=temp_targets.get)
        s2[best_target] -= 1
        if curr==field.index(best_target):
            ans+=6
        else:
            ans+=(field.index(best_target)-curr)%6
        if s2[best_target]==0:
            s2.pop(best_target)
        curr=field.index(best_target)
        
    print('pt2:',ans)

part1()
part2()

