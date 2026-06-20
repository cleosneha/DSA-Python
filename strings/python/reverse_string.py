string = "hello"

# Reverse using slicing
print(string[::-1])

# Reverse using in-place swapping
str_list = list(string)
low = 0
high = len(str_list) - 1
while low <= high:
    str_list[low], str_list[high] = str_list[high], str_list[low]
    low += 1
    high -= 1
print(''.join(str_list))