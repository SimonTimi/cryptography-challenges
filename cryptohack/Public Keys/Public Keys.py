p = 17
q = 23
N = p * q

plaintext = 12

flag = pow(12, 65537, N)
print(flag)
