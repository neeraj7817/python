def armstrong(n):
    s=sum(int(d)**len(str(n)) for d in str(n))

    return s == n
