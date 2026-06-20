num = 12345

temp = num
digits = 0

while temp>0:
    digits +=1
    temp = temp//10
print(digits)