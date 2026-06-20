def reverse(s):
    return s[::-1]

def prefixToinfix(s):
    st = []
    s = reverse(s)
    for c in s:
        if c.isalnum():
            st.append(c)
        else:
            top1 = st.pop()
            top2 = st.pop()
            con = "(" + top1 + c + top2 + ")"
            st.append(con)
    
    return st[-1]

exp = "*+pq-mn"
ans = prefixToinfix(exp)
print(ans)
            