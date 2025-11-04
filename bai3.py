s = input()
nguyenam = 'aeiou'
songuyenam = 0
sophuam = 0
for i in s:
    if i in nguyenam:
        songuyenam += 1
    else:
        sophuam += 1
print(songuyenam)
print(sophuam)