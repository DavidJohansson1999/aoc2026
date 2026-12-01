with open ("input.txt", "r") as file:
    dict = {}
    for line in file.read().splitlines():
        if line not in dict:
            dict[line] = 1
        else:
            dict[line] += 1

    sorted_by_values = {k: v for k, v in sorted(dict.items(), key=lambda item: item[1])}
    top3 = list(sorted_by_values.items())[:3]
    count = 1
    for key, value in top3:
        count = count * int(key)
        print(count)
    print(count)