####2
##from itertools import*
##def f(x,y,z,w):
##    return not((not(x) or y ) and not(w)) or (not(z and (not(y and w))))
##for i in product([0,1], repeat =7):
##    a=[(0,i[0],i[1],1),(i[2],1,i[3],i[4]),(1,0,i[5],i[6])]
##    if len(a)==len(set(a)):
##        for p in permutations('xyzw'):
##            if [f(**dict(zip(p,r)))for r in a]==[0,0,0]:
##                print(p)
####otvet yxwz

####5
##a=[]
##def tr(n):
##    s=''
##    while n>0:
##        s=str(n%3)+s
##        n//=3
##    return s
##for n in range(1,100000):
##    s=tr(n)
##    if n%3==0:
##        s=s+s[-2:]
##    else:
##        s=s+tr(s.count('1')+s.count('2')*2)
##    r=int(s,3)
##    if r>220 and r%2==0:
##        a.append(r)
##print(min(a))

####8
##from itertools import*
##k=0
##for p in product('АВНРЬЯ', repeat=5):
##    k+=1
##    p=''.join(p)
##    if  p[0]!='Я' and p.count('Ь')<=1 and not('ЯЯ') in p:
##        print(k,p)

####13
##from ipaddress import*
##net=ip_network('218.194.82.148/255.255.255.192', 0)
##print(max(net))

####14
##for x in range(1,25):
##    a=1*25**7+1*25**6+3*25**5+5*25**4+3*25**3+x*25**2+1*25**1+2*25**0
##    b=1*25**5+3*25**4+5*25**3+x*25**2+2*25**1+1*25**0
##    c=a+b
##    if c%24==0:
##        print(c//24)

####15
##def f(x, y, a):
##    return (x-3*y<a) or (y>400) or (x>56)
##for a in range(1, 10000):
##    if all(f(x, y, a) for x in range (1,5000) for y in range (1,5000)):
##        print(a)
##        break


def f(x,y):
    if x==y: return 1
    if x<y or x==24: return 0
    else: return f(x-1, y)+f(x-6, y)+f(x//2, y)

print(f(34,29)*f(29,19)*f(19,6))
    
