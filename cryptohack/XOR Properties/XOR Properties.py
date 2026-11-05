from pwn import *

def xor_bytes(a: bytes, b: bytes) -> bytes:
    """XOR two byte strings of equal length."""
    return bytes(x ^ y for x, y in zip(a, b))

def xor_many(*args: bytes) -> bytes:
    """XOR multiple byte strings left-to-right (all must be same length)."""
    from functools import reduce
    return reduce(xor_bytes, args)

key1_hex = "a6c8b6733c9b22de7bc0253266a3867df55acde8635e19c73313" #A
key2_xor_key1_hex = "37dcb292030faa90d07eec17e3b1c6d8daf94c35d4c9191a5e1e" #B ⊕ A 
key2_xor_key3_hex = "c1545756687e7573db23aa1c3452a098b71a7fbf0fddddde5fc1" #B ⊕ C
flag_xor_all_hex = "04ee9855208a2cd59091d04767ae47963170d1660df7f56f5faf" # flag ⊕ ((A ⊕ B) ⊕ C)

# decode hex -> bytes
key1 = bytes.fromhex(key1_hex)
key2_xor_key1 = bytes.fromhex(key2_xor_key1_hex)
key2_xor_key3 = bytes.fromhex(key2_xor_key3_hex)
flag_xor_all = bytes.fromhex(flag_xor_all_hex)

key2 = xor_bytes(key2_xor_key1, key1)
key3 = xor_bytes(key2_xor_key3, key2)
flag = xor_many(flag_xor_all, key1, key2, key3)

print(flag)


