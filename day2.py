def getrange(points, char, pos):
    count = 0

    while True:
        pos = (pos + 1) % len(points)
        count += 1
        if points[pos] == char:
            return count


with open("input.txt", "r") as file:
    program = {}

    for line in file.read().splitlines():
        sp = line
        for i in range(len(line)):
            program[i] = 0

    points = list('roygbv')
    pos = 0
    total = 0

    while len(program) > 0:
        for key in program:
            program[key] = getrange(points, sp[key], pos)

        print(program)
        maxkey = max(program, key=program.get)
        total += program[maxkey]
        pos = points.index(sp[maxkey])
        del program[maxkey]

    print(total)