#!/usr/bin/env python3
letras = ""
for i in range(ord('a'), ord('z') + 1):
    if chr(i) != 'q' and chr(i) != 'e':
        letras += chr(i)
print(letras)

