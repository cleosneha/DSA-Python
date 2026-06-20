def rev(i , string):
    if i >= len(string)//2:
        return True
    
    if string[i] != string[len(string) - i - 1]:
        return False
    
    return rev(i+1 , string)

print(rev(0 , "madam"))
    
    
    
    