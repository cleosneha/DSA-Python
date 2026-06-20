from collections import defaultdict
def frequencyCalculation(arr,n):
    frequency_map = defaultdict(int)
    for i in range(n):
        frequency_map[arr[i]] += 1
    
    maxFreq = 0
    minFreq = len(arr)
    maxEle = None
    minEle = None
    
    for key,value in frequency_map.items():
        if value > maxFreq:
            maxFreq = value
            maxEle = key
        if value < minFreq:
            minFreq = value
            minEle = key
            
    print(f"Frequency of element ", maxEle , " is highest and that is ", maxFreq)
    print(f"Frequency of element ", minEle , " is lowest and that is ", minFreq)
    
list1 = [1,2,3,4,4]
frequencyCalculation(list1,len(list1))
            
    