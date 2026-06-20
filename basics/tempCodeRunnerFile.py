gen = (x*x for x in range (5))
print(gen)

print(next(gen))
for x in gen:
    print(x)