string = "abcwabwcbb"

seen = set()
left = 0
max_len = 0

for right in range(len(string)):
    while string[right] in seen:
        seen.remove(string[right])
        left +=1
    
    seen.add(string[right])
    max_len = max(max_len , right - left + 1)

print(max_len)