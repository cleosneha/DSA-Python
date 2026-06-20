def reverse(arr, low, end):
    while low <= end:
        arr[low] , arr[end] = arr[end] , arr[low]
        low+=1
        end-=1

def rotateArr(arr, str,k):
    n = len(arr)
    k = k%n
    if str == "right":
        reverse(arr,  0,n-1)
        reverse(arr,  0, k-1)
        reverse(arr,k, n-1)
        return arr
        
    elif str == "left":
        reverse(arr,0,k-1)
        reverse(arr,k,n-1)
        reverse(arr,0,n-1)
        return arr

def main():
    arr = [1,2,3,4,5]
    k = 2
    ans1 = rotateArr(arr.copy(), "right",k)
    ans2 = rotateArr(arr.copy(),"left",k)
    print(ans1)
    print(ans2)
    
main()