string = "hello WORld"
print(string)
print(string.capitalize())
print(string.casefold())
print(string.center(20,"#"))
print(string.count("o")) # case sensitive
print(string.lower().count("o"))
print(string.encode())
print(string.endswith("orld"))
string2 = "h\te\tl\tl\to"
print(string2.expandtabs(4)) # default is 8
txt = "Hello Sam!"
mytable = str.maketrans("S", "P")
print(txt.translate(mytable))