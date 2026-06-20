string = "hello world"

print(" ".join(string.split()[::-1]))
# output  - world hello
result = ' '.join(word[::-1] for word in string.split())
print(result)
# output - olleh dlrow

# 1
string = "hello world"

i = len(string) - 1
result = ""

while i >= 0:

    # skip spaces
    while i >= 0 and string[i] == " ":
        i -= 1

    if i<0:
        break
    
    end = i
    
    while i>=0 and string[i]!=" ":
        i -=1
        
    word = string[i+1 : end+1]
    
    if result!="":
        result += " "
    result += word

print(result)

# 2
string = "hello world"

result = ""
word = ""

for ch in string:

    if ch != " ":
        word = ch + word   # reverse word
    else:
        result += word + " "
        word = ""

result += word

print(result)