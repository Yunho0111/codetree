n, m = map(int, input().split())

# Please write your code here.
def lcm(a,b):
    x=1
    y=1
    while(True):
        if a<b:
            c=a*x
            d=b*y
            if c<d:
                x += 1
            elif c>d:
                y += 1
            else:
                print(c)
                break
        elif a>b:
            c=a*x
            d=b*y
            if c<d:
                x += 1
            elif c>d:
                y += 1
            else:
                print(c)
                break
        else:
            print(a)
            break



lcm(n,m)