
a = [1, 2, [3, 4]]
b = a.copy()
c = b
b[0] = 2
print("a:", a)
print("b:", b)
print("c:", c)