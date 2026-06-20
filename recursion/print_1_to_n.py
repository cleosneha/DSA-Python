def printreverse(num):
    if num == 0:
        return
    else:
        print(num , end = " ")
        printreverse(num-1)
        
printreverse(5)

def printstraight(num):
    if num == 0:
        return
    else:
        printstraight(num-1)
        print(num , end = " ")
        
printstraight(5)