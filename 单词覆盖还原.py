s = input()
boy_start = set()
girl_start = set()
for idx,ch in enumerate(s):
    if ch == 'b':
        boy_start.add(idx)
    elif ch == 'o':
        boy_start.add(idx - 1)
    elif ch == 'y':
        boy_start.add(idx - 2)
    elif ch == 'g':
        girl_start.add(idx)
    elif ch == 'i':
        girl_start.add(idx - 1)
    elif ch == 'r':
        girl_start.add(idx - 2)
    elif ch == 'l':
        girl_start.add(idx - 3)
    else:
        continue
print(len(boy_start))
print(len(girl_start))