def printSub(ind ,quesArr, arr = [] ):
    n = len(quesArr)
    if ind >= n:
        print(arr)
        return
    arr.append(quesArr[ind])
    printSub(ind+1, quesArr, arr)
    arr.pop()
    printSub(ind+1, quesArr, arr)
    
arr = [3,1,2]
printSub(0, arr)
     