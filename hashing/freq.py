from collections import defaultdict

def Frequency( arr, n):
        # Create a defaultdict to store frequency of each element
        freq_map = defaultdict(int)

        # Traverse the array and count frequencies
        for i in range(n):
            freq_map[arr[i]] += 1

        # Traverse through the defaultdict and print frequencies
        for key, value in freq_map.items():
            print(key, value)

def freq(arr, n):
    freqmap = defaultdict(int)
    
    for i in range(len(arr)):
        freqmap[arr[i]] += 1
    
    for key,value in freqmap.items():
        print(key, value)

if __name__ == "__main__":
    # Example array
    arr = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
    n = len(arr)
    Frequency(arr, n)
    freq(arr,n)