word = "abcacdee"
# i have two n-r characters - b&d, i have to return first n-r ch b

freq = {}

for ch in word:
    if ch!=" ":
        freq[ch] = freq.get(ch,0)+1
        
for ch in word:
    if freq[ch] == 1:
        print(ch)
        break