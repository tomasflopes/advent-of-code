from math import sqrt

with open(0, "r") as f:
    l = f.readlines()
    seed = l[0].split()[1].strip()
    start = int(l[1].split(":")[1].strip())
    length = int(l[2].split(":")[1].strip())


res = seed
step = 1

while len(res) <= length + start:
  sub = res[step-1:][:step]
  res += sub[::-1]
  step += 1


print("Part 1:", res[start-1:start+length-1])

def char_at(index, seed):
  r = index
  l = 0
  while i >= len(seed):
    step = (-1 + int(sqrt(-4*(len(seed)* 2 - 2*i)))) // 2
    print(step)
    l += step

  return seed[l]


OFFSET = 100000000000000
res = ""
for i in range(length):
  res+=char_at(start+OFFSET+i-1, seed)

print("Part 2:", res)
