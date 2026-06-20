for x in range(10):
    print(x)
    
for x in range(2, 30, 3):
  print(x)
  
print("-----")

# if break was not there, else will execute
for x in range(2, 10):
    print(x)
    if x == 5:
        break
else:
    print("Finally finished!")
