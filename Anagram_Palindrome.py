s1 = input()
s2 = input()

if sorted(s1) == sorted(s2) and s1 == s1[::-1] and s2 == s2[::-1]:
    print("Yepppp")
else:
    print("NOPE")