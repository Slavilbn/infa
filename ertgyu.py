a=[]
def tr(n):
    s=''
    while n>0:
        s=str(n%3)+s
        n//=3
    return s
for n in range(1,100000):
    s=tr(n)
    if n%3==0:
        s=s+s[-2:]
    else:
        s=s+tr(s.count('1')+s.count('2')*2)
    r=int(s,3)
    if r>220 and r%2==0:
        a.append(r)
print(min(a))

##a=[]
##def f(n):
##    t=''
##    while n>0:
##        t=str(n%3)+t
##        n//=3
##    return t
##for n in range(1, 100000):
##    s=f(n)
##    if n%3==0:
##        s=s+s[-2:]
##    else:
##        s=s+f(s.count('1')+s.count('2')*2)
##    r=int(s, 3)
##    if r>220:
##        a.append(r)
##print(min(a))
