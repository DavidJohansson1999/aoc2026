with open ("input.txt", "r") as file:

    corners = []
    r = 0
    for line in file.read().splitlines():
        c = 0
        for char in line:
            if char == '\n':
                continue
            if char == '#':
                corners.append((r,c))
            c += 1
        r += 1

squares = 0
visited = []
for r1,c1 in corners:
    for r2,c2 in corners:
        if (r1,c1) == (r2,c2):
            continue
        r3 = r1 + (c2-c1) 
        c3 = c1 - (r2-r1)
        r4 = r2 + (c2-c1)
        c4 = c2 - (r2-r1)
        points = [(r1,c1), (r2,c2), (r3,c3), (r4,c4)]

        if (r3,c3) in corners and (r4,c4) in corners:
            points = [(r1,c1), (r2,c2), (r3,c3), (r4,c4)]
            square = sorted(points, key=lambda points: (points[1], -points[0]))
            if square in visited:
                continue 
            squares += 1
            visited.append(square)

print(squares)