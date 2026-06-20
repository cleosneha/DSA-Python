num = 153

digits = 0

temp = num
while temp>0:
    digits +=1
    temp = temp//10

temp = num
summation = 0
while temp>0:
    lastDig = temp%10
    summation = summation + lastDig**digits
    temp = temp//10

if summation == num:
    print(f"{num} is an armstrong number")
else:
    print(f"{num} is not an armstrong number")
    