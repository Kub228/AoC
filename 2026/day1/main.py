with open("day1\\day1.txt") as f:
  s=[int(x.strip('\n')) for x in f.readlines()]
t={i:s.count(i) for i in s}

def part1():
  final_l=sorted(t,key=t.get,reverse=True)[:3]
  ans = 1
  for i in final_l:
    ans*=i
  print('pt1:',ans)


def part2():
  final_l=sorted(t,key=t.get)[:3]
  ans = 1
  for i in final_l:
    ans*=i
  print('pt2:',ans)


part1()
part2()