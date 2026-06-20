def postfixToprefix(s):
    st = []
    for c in s:
        if c.isalnum():
            st.append(c)
        else:
            top1 = st.pop()
            top2 = st.pop()
            con = c + top2 + top1
            st.append(con)
    return st[-1]

exp = "ab-de+f*/"
ans = postfixToprefix(exp)
print(ans)