import re
from itertools import product
buttons=re.findall(r'\[(.*?)\]','[/3] [1->9] [oct] [*5] [2] [0->9] [3] [bksp] [*9]')

print(buttons)

def push(n, button):
    match button:
        case _ if (b:=re.fullmatch(r"(\d)", button)):
            return int(str(n)+b.group(1))
        case _ if (b:=re.fullmatch(r"\*(\d)", button)):
            return n*int(b.group(1))
        case _ if (b:=re.fullmatch(r"/(\d)", button)):
            return n//int(b.group(1))
        case _ if (b:=re.fullmatch(r"(\d)->(\d)", button)):
            return int(str(n).replace(b.group(1), b.group(2)))
        case _ if button=="oct":
            return int(oct(n)[2:])
        case _ if button=="bksp":
            return int('0'+str(n)[:-1])

def part1():
    ans={0}
    for button1 in buttons:
        x=push(0, button1)
        ans.add(x)
        for button2 in buttons:
            y=push(x, button2)
            ans.add(y)
            for button3 in buttons:
                z=push(y, button3)
                ans.add(z)
    print('Pt1:',sum(ans))

def part2():
    ans={0}
    todo=[0]
    while todo:
        n=todo.pop()
        for button in buttons:
            x = push(n, button)
            if len(str(x)) <= 4 and x not in ans:
                ans.add(x)
                todo.append(x)
    print('Pt2:',sum(ans))

part1()
part2()