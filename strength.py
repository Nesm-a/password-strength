import math, string

COMMON = {"password", "123456", "qwerty", "letmein", "admin", "welcome", "111111"}

def pool_size(pw):
    size = 0
    if any(c in string.ascii_lowercase for c in pw): size += 26
    if any(c in string.ascii_uppercase for c in pw): size += 26
    if any(c in string.digits for c in pw): size += 10
    if any(c in string.punctuation for c in pw): size += 32
    return size

def entropy_bits(pw):
    if not pw:
        return 0.0
    return len(pw) * math.log2(max(pool_size(pw), 1))

def rate(pw):
    if pw.lower() in COMMON:
        return "very weak"
    bits = entropy_bits(pw)
    if bits < 28: return "very weak"
    if bits < 45: return "weak"
    if bits < 65: return "ok"
    if bits < 90: return "strong"
    return "very strong"

if __name__ == "__main__":
    import sys
    for pw in sys.argv[1:]:
        print(f"{rate(pw):12} {entropy_bits(pw):6.1f} bits")
