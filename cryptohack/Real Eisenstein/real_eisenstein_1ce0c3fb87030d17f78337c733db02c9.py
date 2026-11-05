import math
from decimal import *
getcontext().prec = 100

FLAG = "crypto{???????????????}"
PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103]

h = Decimal(0.0)

for i, c in enumerate(FLAG):
    h += ord(c) * Decimal(PRIMES[i]).sqrt()

ct = math.floor(h*16**64)
print(f"ciphertext: {ct}")

# ciphertext: 1350995397927355657956786955603012410260017344805998076702828160316695004588429433

"""
ATTEMPT: From what I understand from reading this code, I believe the challenge is to write a 
program that will reverse the formula that was created to hide the flag above. This would include
dividing the cipher text number back down from 16^64 and then getting the square roots of each of
the primes in the list then dividng them into the ASCII values of the flag characters(?) I don't 
know how to do that however.
"""