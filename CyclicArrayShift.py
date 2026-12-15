a = [1, 2, 3, 4, 5]
k = 2
n = len(a)
k = k % n
a = a[-k:] + a[:-k]
print(a)
