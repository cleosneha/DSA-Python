def printName(num , name):
    count = 0
    if count == num:
        return
    else:
        print(name)
        printName(num-1, name)

printName(5 , "Sneha")