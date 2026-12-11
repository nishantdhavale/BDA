import hashlib

bits = [0] * 16

def idx(item, salt):
    return int(hashlib.md5((salt + item).encode()).hexdigest(), 16) % len(bits)

def add(item):
    bits[idx(item, "a")] = 1
    bits[idx(item, "b")] = 1

def check(item):
    return "Present" if (bits[idx(item, "a")] and bits[idx(item, "b")]) else "Not Present"

for x in ["apple", "banana"]:
    add(x)

for q in ["apple", "mango", "banana"]:
    print(q, "->", check(q))