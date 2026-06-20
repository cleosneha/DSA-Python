def subset_sum(idx, quesArr,summ=0, ans=[], arr=[]):
    n = len(quesArr)
    if idx >= n:
        ans.append(summ)
        return ans
    # take
    arr.append(quesArr[idx])
    summ+=quesArr[idx]
    subset_sum(idx+1, quesArr, summ, ans, arr)
    # pop
    summ-=quesArr[idx]
    arr.pop()
    subset_sum(idx+1, quesArr, summ, ans, arr)
    return ans

def main():
    arr = [3,1,2]
    sol = subset_sum(0, arr)
    sol.sort()
    print(sol)
    
main()