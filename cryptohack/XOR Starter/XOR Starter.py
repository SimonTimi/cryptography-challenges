from pwn import *
string = "label"
key = 13

flag = xor("label", 13)
print(flag)



