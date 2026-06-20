# reverse the infix
def reverse(s):
    ans = []
    for i in range(len(s)-1, -1,-1):
        if s[i] == "(":
            ans.append(")")
        elif s[i] == ")":
            ans.append("(")
        else:
            ans.append(s[i])
        
    return ("").join(ans)

def precedence(c):
    if c == "^":
        return 3
    elif c == "*" or c == "/":
        return 2
    elif c == "+" or c == "-":
        return 1
    else:
        return -1

def infixToPostfix(s):
    s = reverse(s)
    st = []
    ans = ""
    
    for c in s:
        if c.isalnum():
            ans += c
        elif c == "(":
            st.append("(")
        elif c == ")":
            while st and st[-1] != "(":
                ans += st.pop()
            st.pop() # pop (
        else:
            # here even if the precedence is same, it will pushed into stack
            while st and precedence(c) < precedence(st[-1]):
                ans += st.pop()
            st.append(c)
    while st:
        ans += st.pop()
        
    return reverse(ans)

exp = "(a+b)*c-d+f"
ans = infixToPostfix(exp)
print(ans)

