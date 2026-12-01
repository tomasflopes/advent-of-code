FILE = "input.txt"

def count(m, pos, dir):
    px, py = pos
    dx, dy = dir

    if py > len(m) or px > len(m[0]):
        return 0

    c = 0





with open(FILE) as file:
    lines = file.readlines()

    m = []

    for line in lines:
        line = line.strip()
        l = []
        for c in line:
            l.append(c)
        m.append(l)

    c = count(m, (0, 0), (1, 0))
