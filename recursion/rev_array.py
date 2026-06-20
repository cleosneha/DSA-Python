def rev_list(arr,start,end):
    if start>=end:
        return
    else:
        arr[start] , arr[end] = arr[end] , arr[start]
        rev_list(arr , start+1,end-1)

list1 = [1,2,3,4,5,6]
rev_list(list1 , 0 , len(list1)-1)
print(list1)
    