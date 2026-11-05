import hashlib

#n00b seed
seed = "654e1c2ac6312d8c6441282f155c8ce9"

#hash(x) is the target hash
target_hash = "c89aa2ffb9edcc6604005196b5f0e0e4"

#encode seed to bytes before hashing
seed_bytes = seed.encode('utf-8')

#-----------------------SHA1 Check
calculated_hash = hashlib.sha1(seed_bytes).hexdigest()

print(f"Seed Value (X): {seed}")
print(f"Calculated SHA1 Hash: {calculated_hash}")
print(f"Target Hash: {target_hash}")

if  calculated_hash == target_hash:
    print(f"match found. X = {seed}")

else:
    print("no match was found. Try a different hashing algorithm.")

#-----------------------MD5 Check


calculated_hash = hashlib.md5(seed_bytes).hexdigest()

print(f"Seed Value (X): {seed}")
print(f"Calculated MD5 Hash: {calculated_hash}")
print(f"Target Hash: {target_hash}")

if  calculated_hash == target_hash:
    print(f"match found. X = {seed}")

else:
    print("no match was found. Try a different hashing algorithm.")

