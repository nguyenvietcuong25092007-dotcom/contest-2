s = input()
print(len(s))
dem = {}
for i in s:
    if i in dem:
        dem[i] += 1
    else:
        dem[i] = 1
sapxep = sorted(dem.items(), key=lambda item: item[1], reverse=True)
for i in sapxep:
    print(i)