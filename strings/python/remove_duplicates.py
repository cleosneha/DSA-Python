string = "abdbbda"

seen = set()

res = ""

for ch in string:
    if ch not in seen:
        seen.add(ch)
        res += ch
print(res)