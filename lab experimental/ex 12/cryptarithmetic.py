# Ex 12: Cryptarithmetic puzzle  SEND + MORE = MONEY
from itertools import permutations

letters = "SENDMORY"

def value(word, m):
    n = 0
    for ch in word:
        n = n * 10 + m[ch]
    return n

def solve():
    for digits in permutations(range(10), len(letters)):
        m = dict(zip(letters, digits))
        if m["S"] == 0 or m["M"] == 0:
            continue
        a = value("SEND", m)
        b = value("MORE", m)
        c = value("MONEY", m)
        if a + b == c:
            return m, a, b, c

m, a, b, c = solve()
print("Letter values:")
for ch in letters:
    print("  ", ch, "=", m[ch])
print("\n   SEND  =", a)
print(" + MORE  =", b)
print(" -------------")
print("  MONEY  =", c)
