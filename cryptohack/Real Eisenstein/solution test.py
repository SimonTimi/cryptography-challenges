# requires: pip install mpmath
from mpmath import mp, sqrt, mpf, pslq

# increase precision (number of decimal digits). You may need to increase this
# if PSLQ fails; try multiples of 50 or 100 digits up to a few hundred.
mp.dps = 300

primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
          53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103]

# ciphertext from your script
ct = mp.mpf(1136269674509412708353842948972294549711695870304899125893388468609134417680692146)

# scale factor 16**64
Q = mp.mpf(16) ** 64

# the target real T = ct / Q
T = ct / Q
print("T (approx):", T)

# build the list of reals for PSLQ: sqrt(p1), ..., sqrt(pn), -T
reals = [sqrt(mp.mpf(p)) for p in primes]
reals.append(-T)

# attempt PSLQ
relation = pslq(reals, maxsteps=2000)  # may need to increase maxsteps or mp.dps
print("PSLQ relation:", relation)

if relation:
    # relation is a tuple of integers (r0,...,r_n)
    *r, r_last = relation
    print("r_last =", r_last)
    # If r_last != 0, candidate ASCII codes = r_i / r_last
    if r_last != 0:
        xs = [int(rr // r_last) if rr % r_last == 0 else None for rr in r]
        print("candidate ascii vector (None means not divisible):")
        print(xs)
        # convert to chars if they are sensible
        try:
            s = ''.join(chr(x) for x in xs)
            print("candidate flag:", s)
        except Exception as e:
            print("Couldn't convert to string:", e)
else:
    print("No integer relation found. Try increasing mp.dps or maxsteps.")
