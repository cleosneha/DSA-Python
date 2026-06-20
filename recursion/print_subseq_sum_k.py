def func1(ind, quesArr,k,  summ = 0, arr = []):
    n = len(quesArr)
    if ind >= n:
        if summ == k:
            print(arr)
            return True
        return False
    arr.append(quesArr[ind])
    summ += quesArr[ind]
    res = func1(ind+1, quesArr, k, summ, arr)
    if res:
        return True
    arr.pop()
    summ -= quesArr[ind]
    if func1(ind+1, quesArr, k, summ, arr):
        return True
    return False

def func(ind, quesArr,k,  summ = 0, arr = []):
    n = len(quesArr)
    if ind >= n:
        if summ == k:
            print(arr)
            return
        
    arr.append(quesArr[ind])
    summ += quesArr[ind]
    func1(ind+1, quesArr, k, summ, arr)
    
    arr.pop()
    summ -= quesArr[ind]
    func1(ind+1, quesArr, k, summ, arr)
arr = [1,2,1,1,1]
k = 2
func1(0,arr,2)    

func(0, arr, 2)
    