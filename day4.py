def check_slice(slice, pattern):
    for n in range(len(pattern)):
        m = n % len(slice)

        if slice[m] == pattern[n]:
            pass
        elif slice[m] == '?':
            slice[m] = pattern[n]
        elif pattern[n] == '?':
            pattern[n] = slice[m]
        else:
            return False
    return True



with open ("input.txt", "r") as file:
    sum = 0
    pattern = []
    for line in file.read().splitlines():
        for char in line:
            if char == '\n':
                continue
            pattern.append(char)

    for i in range(1,len(pattern)+1):
        slice = pattern[:i]
        if check_slice(slice.copy(), pattern.copy()):
            sum += len(slice)
            break
    print(sum)
