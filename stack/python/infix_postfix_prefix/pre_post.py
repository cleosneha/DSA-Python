def reverse(s):
    return s[::-1]

def prefixTopostfix(s):
    s = reverse(s)
    st = []
    for c in s:
        if c.isalnum():
            st.append(c)
        else:
            top1 = st.pop()
            top2 = st.pop()
            con = top1 + top2 + c
            st.append(con)
    return st[-1]

exp = "/-ab*+def"
ans = prefixTopostfix(exp)
print(ans)