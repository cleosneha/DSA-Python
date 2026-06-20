def prec(c):
    if c == "^":
        return 3
    elif c == "*" or c == "/":
        return 2
    elif c == "+" or c=="-":
        return 1
    else:
        return -1
    
def isOperand(c):
    if (c>='A' and c<='Z') or (c>='a' and c<='z') or (c>="0" and c<="9"):
        return True
    else:
        return False
    
def infixToPostfix(s):
    stack = []
    ans = ""
    
    for c in s:
        if isOperand(c):
            ans += c
        elif c == "(":
            stack.append("(")
        elif c == ")":
            while stack and stack[-1] != "(":
                ans += stack.pop()
            stack.pop() # pop (
        # if operator
        else:
            # even if the precedence is same, it will be popped
            while stack and prec(c) <= prec(stack[-1]):
                ans += stack.pop()
            stack.append(c) # push operator in stack
    
    while stack:
        ans += stack.pop()
        
    return ans

exp = "a+b*(c^d-e)"
ans = infixToPostfix(exp)
print(ans)
    